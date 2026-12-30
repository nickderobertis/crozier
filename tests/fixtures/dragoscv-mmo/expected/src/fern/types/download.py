

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Download(UniversalBaseModel):
    id: typing.Optional[int] = None
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    url: str
    title: typing.Optional[str] = None
    artist: typing.Optional[str] = None
    duration: typing.Optional[int] = None
    thumbnail: typing.Optional[str] = None
    extractor: typing.Optional[str] = None
    file_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="filePath"), pydantic.Field(alias="filePath")
    ] = None
    file_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fileSize"), pydantic.Field(alias="fileSize")
    ] = None
    format: typing.Optional[str] = None
    quality: typing.Optional[str] = None
    status: typing.Optional[str] = None
    track_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="trackId"), pydantic.Field(alias="trackId")
    ] = None
    error: typing.Optional[str] = None
    downloaded_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="downloadedAt"), pydantic.Field(alias="downloadedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
