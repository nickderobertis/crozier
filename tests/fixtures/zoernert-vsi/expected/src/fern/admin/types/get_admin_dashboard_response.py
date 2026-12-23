

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_admin_dashboard_response_overview import GetAdminDashboardResponseOverview
from .get_admin_dashboard_response_recent_activity_item import GetAdminDashboardResponseRecentActivityItem
from .get_admin_dashboard_response_tier_distribution_item import GetAdminDashboardResponseTierDistributionItem
from .get_admin_dashboard_response_usage_stats_item import GetAdminDashboardResponseUsageStatsItem


class GetAdminDashboardResponse(UniversalBaseModel):
    overview: typing.Optional[GetAdminDashboardResponseOverview] = None
    usage_stats: typing_extensions.Annotated[
        typing.Optional[typing.List[GetAdminDashboardResponseUsageStatsItem]],
        FieldMetadata(alias="usageStats"),
        pydantic.Field(alias="usageStats"),
    ] = None
    tier_distribution: typing_extensions.Annotated[
        typing.Optional[typing.List[GetAdminDashboardResponseTierDistributionItem]],
        FieldMetadata(alias="tierDistribution"),
        pydantic.Field(alias="tierDistribution"),
    ] = None
    recent_activity: typing_extensions.Annotated[
        typing.Optional[typing.List[GetAdminDashboardResponseRecentActivityItem]],
        FieldMetadata(alias="recentActivity"),
        pydantic.Field(alias="recentActivity"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
