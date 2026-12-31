

import typing

DeploymentDiagnostics = typing.Dict[str, typing.Any]
"""
Safe-to-share deployment diagnostics — privacytracker version, Node
version, OS, DB path, schema version, sync state, mutex states. Never
includes annotations, AI keys, or app names.
"""
