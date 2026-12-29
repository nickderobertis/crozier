

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .query_three_query_type import QueryThreeQueryType
from .range_options import RangeOptions


class QueryThree(UniversalBaseModel):
    query_type: typing_extensions.Annotated[
        QueryThreeQueryType, FieldMetadata(alias="queryType"), pydantic.Field(alias="queryType")
    ]
    range: typing.Optional[RangeOptions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
