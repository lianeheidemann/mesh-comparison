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


def initial_similarity(src_pts, tgt_pts):
    """Start for the ICP: the axis rotation whose bounding-box fit gives the lowest symmetric MSE.

    The identity is kept unless another rotation lowers the MSE by more than a negligible tolerance, so
    shapes that already match, or are symmetric, keep the start that ``initial_similarity_from_bboxes`` gives.
    Returns ``(T, index)``, where ``index`` is the position of the chosen rotation in ``AXIS_ROTATIONS``.
    """
    tgt_diag = np.linalg.norm(tgt_pts.max(axis=0) - tgt_pts.min(axis=0))
    tolerance = 1e-9 * tgt_diag ** 2

    best_T, best_index, best_mse = None, 0, np.inf
    for index, R in enumerate(AXIS_ROTATIONS):
        R4 = np.eye(4)
        R4[:3, :3] = R
        T = initial_similarity_from_bboxes(src_pts @ R.T, tgt_pts) @ R4
        mse = symmetric_mse(tgt_pts, apply_transform_points(src_pts, T))
        if best_T is None or mse < best_mse - tolerance:
            best_T, best_index, best_mse = T, index, mse
    return best_T, best_index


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

    init_T, rotation_index = initial_similarity(rm_pts, gt_pts)
    print(f"    Start orientation: axis rotation {rotation_index} of {len(AXIS_ROTATIONS)}")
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
