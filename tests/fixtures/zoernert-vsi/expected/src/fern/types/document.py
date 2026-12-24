

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Document(UniversalBaseModel):
    id: typing.Optional[int] = None
    filename: typing.Optional[str] = None
    file_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fileType"), pydantic.Field(alias="fileType")
    ] = None
    content_preview: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contentPreview"), pydantic.Field(alias="contentPreview")
    ] = None
    qdrant_point_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="qdrantPointId"), pydantic.Field(alias="qdrantPointId")
    ] = None
    collection_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="collectionId"), pydantic.Field(alias="collectionId")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
