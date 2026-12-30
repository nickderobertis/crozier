

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_internal_apps_waldo_v1alpha_calendar_busy import GoogleInternalAppsWaldoV1AlphaCalendarBusy
from .google_internal_apps_waldo_v1alpha_do_not_disturb import GoogleInternalAppsWaldoV1AlphaDoNotDisturb
from .google_internal_apps_waldo_v1alpha_in_meeting import GoogleInternalAppsWaldoV1AlphaInMeeting
from .google_internal_apps_waldo_v1alpha_inactive import GoogleInternalAppsWaldoV1AlphaInactive
from .google_internal_apps_waldo_v1alpha_out_of_office import GoogleInternalAppsWaldoV1AlphaOutOfOffice
from .google_internal_apps_waldo_v1alpha_outside_working_hours import GoogleInternalAppsWaldoV1AlphaOutsideWorkingHours


class GoogleInternalAppsWaldoV1AlphaUserStatus(UniversalBaseModel):
    """
    The actual status of the user. The message contains everything needed for visualisation of this status.
    """

    calendar_busy: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaCalendarBusy],
        FieldMetadata(alias="calendarBusy"),
        pydantic.Field(
            alias="calendarBusy",
            description="Set if the user is temporarily busy and there is not a more specific status derived from calendar that applies (e.g., InMeeting or DoNotDisturb).",
        ),
    ] = None
    """
    Set if the user is temporarily busy and there is not a more specific status derived from calendar that applies (e.g., InMeeting or DoNotDisturb).
    """

    do_not_disturb: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaDoNotDisturb],
        FieldMetadata(alias="doNotDisturb"),
        pydantic.Field(
            alias="doNotDisturb",
            description="Set if the user is in a Focus Time block. Note that this is different than Chat's Do not disturb status, but they may coincide, see: go/focus-time-dnd.",
        ),
    ] = None
    """
    Set if the user is in a Focus Time block. Note that this is different than Chat's Do not disturb status, but they may coincide, see: go/focus-time-dnd.
    """

    in_meeting: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaInMeeting],
        FieldMetadata(alias="inMeeting"),
        pydantic.Field(alias="inMeeting", description="Set if the user is in a meeting."),
    ] = None
    """
    Set if the user is in a meeting.
    """

    inactive: typing.Optional[GoogleInternalAppsWaldoV1AlphaInactive] = pydantic.Field(default=None)
    """
    Set if no other statuses apply.
    """

    out_of_office: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaOutOfOffice],
        FieldMetadata(alias="outOfOffice"),
        pydantic.Field(alias="outOfOffice", description="Set if the user is out of office."),
    ] = None
    """
    Set if the user is out of office.
    """

    outside_working_hours: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaOutsideWorkingHours],
        FieldMetadata(alias="outsideWorkingHours"),
        pydantic.Field(alias="outsideWorkingHours", description="Set if the user doesn't work at this time."),
    ] = None
    """
    Set if the user doesn't work at this time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
