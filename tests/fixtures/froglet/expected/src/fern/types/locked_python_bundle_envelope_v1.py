

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .locked_python_bundle_artifact import LockedPythonBundleArtifact
from .locked_python_bundle_envelope_v1schema_version import LockedPythonBundleEnvelopeV1SchemaVersion
from .python_lock_manifest_v1 import PythonLockManifestV1


class LockedPythonBundleEnvelopeV1(UniversalBaseModel):
    """
    Provider-private, resolver-free package containing exact UTF-8 source, its canonical lock, and any hash-pinned pure-Python wheels. The package binding is the SHA-256 of this entire canonical envelope, not a source-only hash.
    """

    schema_version: LockedPythonBundleEnvelopeV1SchemaVersion
    lock: PythonLockManifestV1
    lock_sha256: str
    source_base64: str
    artifacts: typing.Optional[typing.List[LockedPythonBundleArtifact]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
