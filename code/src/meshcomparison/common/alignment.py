import itertools

import numpy as np

from .distances import maybe_subsample, symmetric_mse
from .transforms import apply_transform_points


def _axis_rotations():
    """The 24 proper rotations that map each axis onto an axis, identity first."""
    rotations = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1.0, -1.0), repeat=3):
            R = np.zeros((3, 3))
            for i in range(3):
                R[i, perm[i]] = signs[i]
            if np.linalg.det(R) > 0:
                rotations.append(R)
    rotations.sort(key=lambda R: not np.array_equal(R, np.eye(3)))
    return rotations


AXIS_ROTATIONS = _axis_rotations()


def to_o3d_pcd(points):
    import open3d as o3d

    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points.astype(np.float64))
    return pcd


def initial_similarity_from_bboxes(src_pts, tgt_pts):
    src_center = src_pts.mean(axis=0)
    tgt_center = tgt_pts.mean(axis=0)

    src_diag = np.linalg.norm(src_pts.max(axis=0) - src_pts.min(axis=0)) + 1e-12
    tgt_diag = np.linalg.norm(tgt_pts.max(axis=0) - tgt_pts.min(axis=0)) + 1e-12
    s = tgt_diag / src_diag

    T = np.eye(4, dtype=np.float64)
    T[:3, :3] = np.eye(3) * s
    T[:3, 3] = tgt_center - s * src_center
    return T


SCREEN_ROTATIONS = 600      # spread over all of SO(3), besides the 24 axis rotations
SCREEN_POINTS = 1000        # points per mesh used to rank every candidate
REFINE_CANDIDATES = 20      # best screened candidates that get a short ICP
REFINE_POINTS = 3000        # points per mesh used by the short ICP runs
REFINE_TOLERANCE = 0.01     # the identity start is kept if its refined MSE is within 1% of the best


def _spread_rotations(n):
    """``n`` rotations spread over SO(3) by the super-Fibonacci sequence (deterministic, no random draws)."""
    from scipy.spatial.transform import Rotation

    s = np.arange(n) + 0.5
    r, R = np.sqrt(s / n), np.sqrt(1.0 - s / n)
    a = 2.0 * np.pi * s / np.sqrt(2.0)
    b = 2.0 * np.pi * s / 1.533751168755204288118041
    quaternions = np.stack([r * np.sin(a), r * np.cos(a), R * np.sin(b), R * np.cos(b)], axis=1)
    return Rotation.from_quat(quaternions).as_matrix()


def _candidate_transform(src_pts, tgt_pts, R):
    R4 = np.eye(4)
    R4[:3, :3] = R
    return initial_similarity_from_bboxes(src_pts @ R.T, tgt_pts) @ R4


def initial_similarity(src_pts, tgt_pts):
    """Start for the ICP, searched over any rotation of the RM.

    1. Screening: every candidate rotation (24 axis turns + ``SCREEN_ROTATIONS`` spread ones) gets the
       bounding-box fit and its symmetric MSE on ``SCREEN_POINTS`` points.
    2. Refinement: the best ``REFINE_CANDIDATES`` plus the identity get a short similarity ICP on
       ``REFINE_POINTS`` points; the lowest refined MSE wins.
    3. If the identity start is within ``REFINE_TOLERANCE`` of that winner, the identity start
       (``initial_similarity_from_bboxes``) is returned, so shapes that already fit keep today's start.

    Returns ``(T, index)``: ``index`` is the candidate chosen (0 = identity) and ``T`` the start to give the ICP.
    """
    import open3d as o3d

    rotations = AXIS_ROTATIONS + list(_spread_rotations(SCREEN_ROTATIONS))

    sscr = maybe_subsample(src_pts, SCREEN_POINTS, seed=1)
    tscr = maybe_subsample(tgt_pts, SCREEN_POINTS, seed=2)
    screened = []
    for index, R in enumerate(rotations):
        T = _candidate_transform(sscr, tscr, R)
        screened.append((symmetric_mse(tscr, apply_transform_points(sscr, T)), index))
    screened.sort()
    shortlist = [0] + [index for _, index in screened[:REFINE_CANDIDATES] if index != 0]

    src = maybe_subsample(src_pts, REFINE_POINTS, seed=1)
    tgt = maybe_subsample(tgt_pts, REFINE_POINTS, seed=2)
    est = o3d.pipelines.registration.TransformationEstimationPointToPoint(with_scaling=True)
    criteria = o3d.pipelines.registration.ICPConvergenceCriteria(max_iteration=30)
    s_pcd, t_pcd = to_o3d_pcd(src), to_o3d_pcd(tgt)

    refined = {}
    for index in shortlist:
        start = _candidate_transform(src, tgt, rotations[index])
        coarse = o3d.pipelines.registration.registration_icp(s_pcd, t_pcd, 0.25, start, est, criteria)
        fine = o3d.pipelines.registration.registration_icp(s_pcd, t_pcd, 0.05, coarse.transformation, est, criteria)
        refined[index] = (symmetric_mse(tgt, apply_transform_points(src, fine.transformation)), fine.transformation)

    best_index = min(refined, key=lambda i: refined[i][0])
    best_mse = refined[best_index][0]
    tgt_diag = np.linalg.norm(tgt_pts.max(axis=0) - tgt_pts.min(axis=0))
    if refined[0][0] <= best_mse * (1.0 + REFINE_TOLERANCE) + 1e-9 * tgt_diag ** 2:
        return initial_similarity_from_bboxes(src_pts, tgt_pts), 0
    return refined[best_index][1], best_index


def similarity_icp_align(rm_vertices, gt_vertices,
                         coarse_dist=0.25,
                         fine_dist=0.05,
                         max_points=50000,
                         max_iter=100):
    """
    Similarity ICP: rotation + translation + uniform scale.
    """
    import open3d as o3d

    rm_pts = maybe_subsample(rm_vertices, max_points=max_points, seed=1)
    gt_pts = maybe_subsample(gt_vertices, max_points=max_points, seed=2)

    src = to_o3d_pcd(rm_pts)
    tgt = to_o3d_pcd(gt_pts)

    init_T, start_index = initial_similarity(rm_pts, gt_pts)
    print(f"    Start: candidate {start_index} of {len(AXIS_ROTATIONS) + SCREEN_ROTATIONS} (0 = identity)")
    est = o3d.pipelines.registration.TransformationEstimationPointToPoint(with_scaling=True)

    coarse = o3d.pipelines.registration.registration_icp(
        src, tgt, coarse_dist, init_T, est,
        o3d.pipelines.registration.ICPConvergenceCriteria(max_iteration=max_iter)
    )

    fine = o3d.pipelines.registration.registration_icp(
        src, tgt, fine_dist, coarse.transformation, est,
        o3d.pipelines.registration.ICPConvergenceCriteria(max_iteration=max_iter)
    )

    return fine.transformation, fine.fitness, fine.inlier_rmse
