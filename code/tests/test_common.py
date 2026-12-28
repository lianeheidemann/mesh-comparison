import numpy as np
import pytest
from scipy.spatial.transform import Rotation

from meshcomparison.common.alignment import (
    AXIS_ROTATIONS,
    initial_similarity,
    initial_similarity_from_bboxes,
    similarity_icp_align,
)
from meshcomparison.common.distances import maybe_subsample, symmetric_mse
from meshcomparison.common.transforms import apply_transform_points


@pytest.fixture
def cloud():
    rng = np.random.default_rng(0)
    return rng.random((200, 3))


def test_symmetric_mse_zero_for_identical_clouds(cloud):
    assert symmetric_mse(cloud, cloud.copy()) == pytest.approx(0.0)


def test_maybe_subsample_limits_size(cloud):
    assert len(maybe_subsample(cloud, max_points=50)) == 50
    assert maybe_subsample(cloud, max_points=1000) is cloud


def test_bbox_similarity_aligns_scaled_shifted_cloud(cloud):
    moved = cloud * 2.0 + np.array([1.0, -2.0, 3.0])
    T = initial_similarity_from_bboxes(moved, cloud)
    back = apply_transform_points(moved, T)
    assert np.allclose(back.min(axis=0), cloud.min(axis=0), atol=1e-6)
    assert np.allclose(back.max(axis=0), cloud.max(axis=0), atol=1e-6)


def _anisotropic_cloud():
    """Random points stretched on each axis, so that no rotation maps the cloud onto itself."""
    rng = np.random.default_rng(3)
    return rng.random((300, 3)) * np.array([1.0, 2.0, 3.0])


def _rotated(points, rotvec, scale, shift):
    R = Rotation.from_rotvec(rotvec).as_matrix()
    return (points @ R.T) * scale + shift


ARBITRARY_ROTATIONS = [np.array([0.3, -1.1, 0.7]), np.array([2.0, 0.4, -0.9]), np.array([-1.4, 1.9, 0.2])]


def test_axis_rotations_are_the_24_proper_quarter_turns():
    assert len(AXIS_ROTATIONS) == 24
    assert np.array_equal(AXIS_ROTATIONS[0], np.eye(3))  # identity first
    for R in AXIS_ROTATIONS:
        assert np.allclose(R @ R.T, np.eye(3))
        assert np.isclose(np.linalg.det(R), 1.0)


def test_initial_similarity_keeps_identity_for_matching_shapes(cloud):
    T, index = initial_similarity(cloud.copy(), cloud)
    assert index == 0
    assert np.allclose(T, initial_similarity_from_bboxes(cloud.copy(), cloud))


@pytest.mark.parametrize("rotvec", ARBITRARY_ROTATIONS)
def test_initial_similarity_finds_an_arbitrary_rotation(rotvec):
    gt = _anisotropic_cloud()
    rm = _rotated(gt, rotvec, 2.0, np.array([0.5, -0.2, 1.0]))

    T, index = initial_similarity(rm, gt)
    assert index != 0
    assert symmetric_mse(apply_transform_points(rm, T), gt) < 1e-4  # the start is already close


@pytest.mark.parametrize("rotvec", ARBITRARY_ROTATIONS)
def test_icp_aligns_an_arbitrarily_rotated_and_scaled_cloud(rotvec):
    gt = _anisotropic_cloud()
    rm = _rotated(gt, rotvec, 0.5, np.array([2.0, 0.0, -1.0]))

    T, _, _ = similarity_icp_align(rm, gt)
    assert symmetric_mse(apply_transform_points(rm, T), gt) < 1e-6
    assert np.isclose(np.cbrt(np.linalg.det(T[:3, :3])), 2.0, rtol=1e-3)


def test_initial_similarity_is_deterministic():
    gt = _anisotropic_cloud()
    rm = _rotated(gt, ARBITRARY_ROTATIONS[0], 2.0, np.zeros(3))
    T1, index1 = initial_similarity(rm, gt)
    T2, index2 = initial_similarity(rm, gt)
    assert index1 == index2
    assert np.array_equal(T1, T2)
