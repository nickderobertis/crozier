

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .artifact_capability import ArtifactCapability
from .artifact_confidence_encoding import ArtifactConfidenceEncoding
from .artifact_preview import ArtifactPreview
from .artifact_role import ArtifactRole


class Artifact(UniversalBaseModel):
    path: str
    size: int
    sha256: str
    url: str
    table_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Bounded table-page URL when the artifact is declared table-capable.
    """

    ndarray_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Bounded numeric projection URL for JSON, CSV, TSV, NPY, and NPZ artifacts.
    """

    media_type: str
    preview: typing.Optional[ArtifactPreview] = None
    capability: ArtifactCapability = pydantic.Field()
    """
    Generic rendering capability. Consumers fall back to download for unknown and download_only.
    """

    role: ArtifactRole
    confidence_encoding: typing.Optional[ArtifactConfidenceEncoding] = pydantic.Field(default=None)
    """
    Optional task-declared structure confidence encoding.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
