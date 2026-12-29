

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ArtifactVersion(UniversalBaseModel):
    """
    Metadata describing a specific version of an artifact.
    """

    version: int = pydantic.Field()
    """
    Monotonically increasing identifier for the artifact version.
    """

    canonical_uri: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="canonicalUri"),
        pydantic.Field(alias="canonicalUri", description="Canonical URI referencing the persisted artifact payload."),
    ]
    """
    Canonical URI referencing the persisted artifact payload.
    """

    custom_metadata: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="customMetadata"),
        pydantic.Field(alias="customMetadata", description="Optional user-supplied metadata stored with the artifact."),
    ] = None
    """
    Optional user-supplied metadata stored with the artifact.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="Unix timestamp (seconds) when the version record was created."),
    ] = None
    """
    Unix timestamp (seconds) when the version record was created.
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(alias="mimeType", description="MIME type when the artifact payload is stored as binary data."),
    ] = None
    """
    MIME type when the artifact payload is stored as binary data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
