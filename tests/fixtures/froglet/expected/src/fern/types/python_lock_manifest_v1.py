

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .python_lock_manifest_v1schema_version import PythonLockManifestV1SchemaVersion
from .python_locked_artifact import PythonLockedArtifact
from .python_runtime_lock import PythonRuntimeLock


class PythonLockManifestV1(UniversalBaseModel):
    schema_version: PythonLockManifestV1SchemaVersion
    source_sha256: str
    runtime: PythonRuntimeLock
    artifacts: typing.Optional[typing.List[PythonLockedArtifact]] = pydantic.Field(default=None)
    """
    Sorted, unique, hash-pinned pure-Python wheel declarations.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
