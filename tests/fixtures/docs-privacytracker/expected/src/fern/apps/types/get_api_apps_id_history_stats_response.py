

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_apps_id_history_stats_response_category_trend_item import (
    GetApiAppsIdHistoryStatsResponseCategoryTrendItem,
)
from .get_api_apps_id_history_stats_response_quarterly_item import GetApiAppsIdHistoryStatsResponseQuarterlyItem


class GetApiAppsIdHistoryStatsResponse(UniversalBaseModel):
    category_trend: typing_extensions.Annotated[
        typing.Optional[typing.List[GetApiAppsIdHistoryStatsResponseCategoryTrendItem]],
        FieldMetadata(alias="categoryTrend"),
        pydantic.Field(alias="categoryTrend"),
    ] = None
    quarterly: typing.Optional[typing.List[GetApiAppsIdHistoryStatsResponseQuarterlyItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
