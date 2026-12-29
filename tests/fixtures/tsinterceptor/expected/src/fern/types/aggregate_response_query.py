

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .aggregate_response_query_filters import AggregateResponseQueryFilters
from .aggregate_response_query_time_range import AggregateResponseQueryTimeRange


class AggregateResponseQuery(UniversalBaseModel):
    dimension: typing.Optional[str] = pydantic.Field(default=None)
    """
    The dimension being queried
    """

    time_range: typing_extensions.Annotated[
        typing.Optional[AggregateResponseQueryTimeRange],
        FieldMetadata(alias="timeRange"),
        pydantic.Field(alias="timeRange"),
    ] = None
    filters: typing.Optional[AggregateResponseQueryFilters] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
