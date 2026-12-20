"""JSON Merge Patch (RFC 7386)."""

from typing import Any

from .const import MERGE_PATCH_MAX_DEPTH


def merge_patch(target: Any, patch: Any, max_depth: int = MERGE_PATCH_MAX_DEPTH) -> Any:
    """Apply a JSON merge patch to the target without modifying it.

    Objects are merged recursively up to max_depth, null removes a key,
    anything else replaces. Raises ValueError if nesting exceeds max_depth.

    target: the JSON document to patch
    patch: the JSON merge patch
    max_depth: maximum allowed object nesting depth"""
    if max_depth < 0:
        raise ValueError("MERGE_PATCH_DEPTH_EXCEEDED")
    if not isinstance(patch, dict):
        return patch
    result = dict(target) if isinstance(target, dict) else {}
    for key, value in patch.items():
        if value is None:
            result.pop(key, None)
        else:
            result[key] = merge_patch(result.get(key), value, max_depth=max_depth - 1)
    return result
