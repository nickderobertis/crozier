

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_calypso_apps_universal_au_live_op_detail_event_type import (
    QualityCalypsoAppsUniversalAuLiveOpDetailEventType,
)
from .quality_calypso_apps_universal_au_live_op_event import QualityCalypsoAppsUniversalAuLiveOpEvent
from .quality_calypso_apps_universal_au_live_op_format import QualityCalypsoAppsUniversalAuLiveOpFormat


class QualityCalypsoAppsUniversalAuLiveOpDetail(UniversalBaseModel):
    """
    Contains the needed information for serving a single LiveOp/LiveEvent on AU. Next ID: 9
    """

    country_level_schedule_information: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, QualityCalypsoAppsUniversalAuLiveOpEvent]],
        FieldMetadata(alias="countryLevelScheduleInformation"),
        pydantic.Field(
            alias="countryLevelScheduleInformation",
            description="Key is country, and value is the schedule information in that country.",
        ),
    ] = None
    """
    Key is country, and value is the schedule information in that country.
    """

    default_format_information: typing_extensions.Annotated[
        typing.Optional[QualityCalypsoAppsUniversalAuLiveOpFormat],
        FieldMetadata(alias="defaultFormatInformation"),
        pydantic.Field(
            alias="defaultFormatInformation",
            description="Fallback option for the LiveOp format. We will try en-US -> en -> any locale and get the first one that is available.",
        ),
    ] = None
    """
    Fallback option for the LiveOp format. We will try en-US -> en -> any locale and get the first one that is available.
    """

    default_schedule_information: typing_extensions.Annotated[
        typing.Optional[QualityCalypsoAppsUniversalAuLiveOpEvent],
        FieldMetadata(alias="defaultScheduleInformation"),
        pydantic.Field(
            alias="defaultScheduleInformation",
            description="Fallback option for the LiveOp event scheduling information. Will use earliest start time and last end time from PDC LiveOps data dump.",
        ),
    ] = None
    """
    Fallback option for the LiveOp event scheduling information. Will use earliest start time and last end time from PDC LiveOps data dump.
    """

    event_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="eventId"), pydantic.Field(alias="eventId", description="android")
    ] = None
    """
    android
    """

    event_type: typing_extensions.Annotated[
        typing.Optional[QualityCalypsoAppsUniversalAuLiveOpDetailEventType],
        FieldMetadata(alias="eventType"),
        pydantic.Field(alias="eventType", description="[REQUIRED] type of live op event."),
    ] = None
    """
    [REQUIRED] type of live op event.
    """

    event_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="eventUrl"), pydantic.Field(alias="eventUrl", description="ios")
    ] = None
    """
    ios
    """

    locale_level_format_information: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, QualityCalypsoAppsUniversalAuLiveOpFormat]],
        FieldMetadata(alias="localeLevelFormatInformation"),
        pydantic.Field(
            alias="localeLevelFormatInformation",
            description="Key is locale, and value is the format information for that locale.",
        ),
    ] = None
    """
    Key is locale, and value is the format information for that locale.
    """

    priority: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
