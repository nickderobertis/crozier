

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SearchResult(UniversalBaseModel):
    id: typing.Optional[str] = None
    filename: typing.Optional[str] = None
    content_preview: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contentPreview"), pydantic.Field(alias="contentPreview")
    ] = None
    file_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fileType"), pydantic.Field(alias="fileType")
    ] = None
    collection_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="collectionId"), pydantic.Field(alias="collectionId")
    ] = None
    collection_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="collectionName"), pydantic.Field(alias="collectionName")
    ] = None
    similarity: typing.Optional[float] = None
    qdrant_point_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="qdrantPointId"), pydantic.Field(alias="qdrantPointId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
