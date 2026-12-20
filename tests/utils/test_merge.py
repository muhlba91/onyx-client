"""Tests for the JSON merge patch."""

import pytest

from onyx_client.utils.merge import merge_patch


@pytest.mark.parametrize(
    ("target", "patch", "expected"),
    [
        # RFC 7386, Appendix A
        ({"a": "b"}, {"a": "c"}, {"a": "c"}),
        ({"a": "b"}, {"b": "c"}, {"a": "b", "b": "c"}),
        ({"a": "b"}, {"a": None}, {}),
        ({"a": "b", "b": "c"}, {"a": None}, {"b": "c"}),
        ({"a": ["b"]}, {"a": "c"}, {"a": "c"}),
        ({"a": "c"}, {"a": ["b"]}, {"a": ["b"]}),
        ({"a": {"b": "c"}}, {"a": {"b": "d", "c": None}}, {"a": {"b": "d"}}),
        ({"a": [{"b": "c"}]}, {"a": [1]}, {"a": [1]}),
        (["a", "b"], ["c", "d"], ["c", "d"]),
        ({"a": "b"}, ["c"], ["c"]),
        ({"a": "foo"}, None, None),
        ({"a": "foo"}, "bar", "bar"),
        ({"e": None}, {"a": 1}, {"e": None, "a": 1}),
        ([1, 2], {"a": "b", "c": None}, {"a": "b"}),
        ({}, {"a": {"bb": {"ccc": None}}}, {"a": {"bb": {}}}),
    ],
)
def test_merge_patch(target, patch, expected):
    assert merge_patch(target, patch) == expected


def test_merge_patch_does_not_modify_target():
    target = {"a": {"b": "c"}}
    merge_patch(target, {"a": {"b": None}})
    assert target == {"a": {"b": "c"}}


def _nested_dict(depth: int) -> dict:
    value: object = 1
    for _ in range(depth):
        value = {"a": value}
    return value


def test_merge_patch_at_max_depth():
    nested = _nested_dict(64)
    assert merge_patch({}, nested) == nested


def test_merge_patch_exceeds_max_depth():
    with pytest.raises(ValueError, match="MERGE_PATCH_DEPTH_EXCEEDED"):
        merge_patch({}, _nested_dict(65))


def test_merge_patch_zero_max_depth_scalar():
    assert merge_patch({}, 1, max_depth=0) == 1
    with pytest.raises(ValueError, match="MERGE_PATCH_DEPTH_EXCEEDED"):
        merge_patch({}, {"a": 1}, max_depth=0)
