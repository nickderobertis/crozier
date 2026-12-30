

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_birthday_age_disable_grace_period_grace_period_type import (
    AppsPeopleOzExternalMergedpeopleapiBirthdayAgeDisableGracePeriodGracePeriodType,
)
from .apps_people_oz_external_mergedpeopleapi_birthday_age_disable_grace_period_manual_grace_period_info import (
    AppsPeopleOzExternalMergedpeopleapiBirthdayAgeDisableGracePeriodManualGracePeriodInfo,
)
from .google_type_date import GoogleTypeDate


class AppsPeopleOzExternalMergedpeopleapiBirthdayAgeDisableGracePeriod(UniversalBaseModel):
    """
    Whether this field is set or not determines whether an account is in the grace period. While in the grace period, the user is unable to change their birthday on their own, and will be age-disabled if they don't act in a limited amount of time. Applies only to ServiceData Birthday. Users enter the grace period if they choose a birthday below the Age of Consent (go/aoc). After the grace period ends, the account will be age disabled. See go/age-disable-grace-period-dd.
    """

    calendar_day: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDate],
        FieldMetadata(alias="calendarDay"),
        pydantic.Field(
            alias="calendarDay",
            description="Provisional birthday <AoC the user provided, which made them enter the grace period. The main birthday fields were not altered yet while in the grace period.",
        ),
    ] = None
    """
    Provisional birthday <AoC the user provided, which made them enter the grace period. The main birthday fields were not altered yet while in the grace period.
    """

    grace_period_end: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gracePeriodEnd"),
        pydantic.Field(
            alias="gracePeriodEnd",
            description="Timestamp which signifies the end of the grace period for this account.",
        ),
    ] = None
    """
    Timestamp which signifies the end of the grace period for this account.
    """

    grace_period_start: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gracePeriodStart"),
        pydantic.Field(
            alias="gracePeriodStart",
            description="Timestamp which signifies the start of the grace period for this account.",
        ),
    ] = None
    """
    Timestamp which signifies the start of the grace period for this account.
    """

    grace_period_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiBirthdayAgeDisableGracePeriodGracePeriodType],
        FieldMetadata(alias="gracePeriodType"),
        pydantic.Field(alias="gracePeriodType"),
    ] = None
    manual_grace_period_info: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiBirthdayAgeDisableGracePeriodManualGracePeriodInfo],
        FieldMetadata(alias="manualGracePeriodInfo"),
        pydantic.Field(alias="manualGracePeriodInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
