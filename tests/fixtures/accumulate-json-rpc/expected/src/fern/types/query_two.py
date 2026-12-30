

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .hash import Hash
from .query_two_query_type import QueryTwoQueryType
from .range_options import RangeOptions


class QueryTwo(UniversalBaseModel):
    query_type: typing_extensions.Annotated[
        QueryTwoQueryType, FieldMetadata(alias="queryType"), pydantic.Field(alias="queryType")
    ]
    index: typing.Optional[int] = None
    entry: typing.Optional[Hash] = None
    range: typing.Optional[RangeOptions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
