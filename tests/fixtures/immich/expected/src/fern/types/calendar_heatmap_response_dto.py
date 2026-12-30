

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .calendar_heatmap_response_dto_series_item import CalendarHeatmapResponseDtoSeriesItem


class CalendarHeatmapResponseDto(UniversalBaseModel):
    from_: typing_extensions.Annotated[
        str, FieldMetadata(alias="from"), pydantic.Field(alias="from", description="Start date in UTC")
    ]
    """
    Start date in UTC
    """

    series: typing.List[CalendarHeatmapResponseDtoSeriesItem]
    to: str = pydantic.Field()
    """
    End date in UTC
    """

    total_count: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="totalCount"),
        pydantic.Field(alias="totalCount", description="Total activity count over the period"),
    ]
    """
    Total activity count over the period
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
