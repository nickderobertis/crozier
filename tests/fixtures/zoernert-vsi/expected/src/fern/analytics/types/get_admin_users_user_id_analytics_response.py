

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.user import User
from .get_admin_users_user_id_analytics_response_daily_usage_item import (
    GetAdminUsersUserIdAnalyticsResponseDailyUsageItem,
)
from .get_admin_users_user_id_analytics_response_monthly_usage_item import (
    GetAdminUsersUserIdAnalyticsResponseMonthlyUsageItem,
)


class GetAdminUsersUserIdAnalyticsResponse(UniversalBaseModel):
    user: typing.Optional[User] = None
    monthly_usage: typing_extensions.Annotated[
        typing.Optional[typing.List[GetAdminUsersUserIdAnalyticsResponseMonthlyUsageItem]],
        FieldMetadata(alias="monthlyUsage"),
        pydantic.Field(alias="monthlyUsage"),
    ] = None
    daily_usage: typing_extensions.Annotated[
        typing.Optional[typing.List[GetAdminUsersUserIdAnalyticsResponseDailyUsageItem]],
        FieldMetadata(alias="dailyUsage"),
        pydantic.Field(alias="dailyUsage"),
    ] = None
    limits: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
