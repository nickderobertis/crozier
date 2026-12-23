

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetCollectionsIdStatsResponseData(UniversalBaseModel):
    document_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="documentCount"), pydantic.Field(alias="documentCount")
    ] = None
    total_content_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalContentSize"), pydantic.Field(alias="totalContentSize")
    ] = None
    avg_content_size: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="avgContentSize"), pydantic.Field(alias="avgContentSize")
    ] = None
    last_updated: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastUpdated"), pydantic.Field(alias="lastUpdated")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
