

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .date import Date


class SearchApplicationUserStats(UniversalBaseModel):
    date: typing.Optional[Date] = pydantic.Field(default=None)
    """
    The date for which session stats were calculated. Stats calculated on the next day close to midnight are returned.
    """

    one_day_active_users_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="oneDayActiveUsersCount"),
        pydantic.Field(
            alias="oneDayActiveUsersCount", description="The count of unique active users in the past one day"
        ),
    ] = None
    """
    The count of unique active users in the past one day
    """

    seven_days_active_users_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sevenDaysActiveUsersCount"),
        pydantic.Field(
            alias="sevenDaysActiveUsersCount", description="The count of unique active users in the past seven days"
        ),
    ] = None
    """
    The count of unique active users in the past seven days
    """

    thirty_days_active_users_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thirtyDaysActiveUsersCount"),
        pydantic.Field(
            alias="thirtyDaysActiveUsersCount", description="The count of unique active users in the past thirty days"
        ),
    ] = None
    """
    The count of unique active users in the past thirty days
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
