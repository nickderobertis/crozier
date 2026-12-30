

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .hash import Hash
from .query_one_query_type import QueryOneQueryType
from .range_options import RangeOptions


class QueryOne(UniversalBaseModel):
    query_type: typing_extensions.Annotated[
        QueryOneQueryType, FieldMetadata(alias="queryType"), pydantic.Field(alias="queryType")
    ]
    index: typing.Optional[int] = None
    entry: typing.Optional[Hash] = None
    range: typing.Optional[RangeOptions] = None
    include_receipt: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="includeReceipt"), pydantic.Field(alias="includeReceipt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
