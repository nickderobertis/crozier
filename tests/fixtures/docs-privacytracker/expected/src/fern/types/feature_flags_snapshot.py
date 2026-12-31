

import typing

from .feature_flags_snapshot_value import FeatureFlagsSnapshotValue

FeatureFlagsSnapshot = typing.Dict[str, FeatureFlagsSnapshotValue]
"""
Resolved values for every flag the current build knows about. Keys follow
`flag.<surface>.<area>.<feature>`; values are the resolution after
hard-default → audience → goals → accessibility → runtime → override.
"""
