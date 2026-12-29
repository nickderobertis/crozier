

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dimensions_response_query_dimensions_item import DimensionsResponseQueryDimensionsItem
from .dimensions_response_query_filters import DimensionsResponseQueryFilters
from .dimensions_response_query_time_range import DimensionsResponseQueryTimeRange


class DimensionsResponseQuery(UniversalBaseModel):
    dimensions: typing.Optional[typing.List[DimensionsResponseQueryDimensionsItem]] = pydantic.Field(default=None)
    """
    The dimensions that were queried
    """

    time_range: typing_extensions.Annotated[
        typing.Optional[DimensionsResponseQueryTimeRange],
        FieldMetadata(alias="timeRange"),
        pydantic.Field(alias="timeRange"),
    ] = None
    filters: typing.Optional[DimensionsResponseQueryFilters] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
