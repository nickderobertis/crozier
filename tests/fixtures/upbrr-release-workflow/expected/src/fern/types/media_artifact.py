

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_artifact_kind import MediaArtifactKind
from .public_resource_id import PublicResourceId
from .screenshot_purpose import ScreenshotPurpose


class MediaArtifact(UniversalBaseModel):
    disc_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="discId"), pydantic.Field(alias="discId")
    ] = None
    disc_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="discName"), pydantic.Field(alias="discName")
    ] = None
    height: typing.Optional[int] = None
    host: typing.Optional[str] = None
    id: PublicResourceId
    index: typing.Optional[int] = None
    kind: MediaArtifactKind
    order: typing.Optional[int] = None
    purpose: ScreenshotPurpose
    selected: bool
    size_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sizeBytes"), pydantic.Field(alias="sizeBytes")
    ] = None
    source: typing.Optional[str] = None
    timestamp_seconds: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="timestampSeconds"), pydantic.Field(alias="timestampSeconds")
    ] = None
    url: typing.Optional[str] = None
    width: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
