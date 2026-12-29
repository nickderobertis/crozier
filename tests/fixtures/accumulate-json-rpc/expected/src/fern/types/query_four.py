

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .query_four_query_type import QueryFourQueryType
from .range_options import RangeOptions


class QueryFour(UniversalBaseModel):
    query_type: typing_extensions.Annotated[
        QueryFourQueryType, FieldMetadata(alias="queryType"), pydantic.Field(alias="queryType")
    ]
    range: typing.Optional[RangeOptions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
