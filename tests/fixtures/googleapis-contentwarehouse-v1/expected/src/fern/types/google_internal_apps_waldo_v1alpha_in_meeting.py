

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleInternalAppsWaldoV1AlphaInMeeting(UniversalBaseModel):
    """
    The status indicating the user is in a meeting.
    """

    committed_until: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="committedUntil"),
        pydantic.Field(
            alias="committedUntil",
            description="The time when the user will either stop being committed or change commitment type (i.e. InMeeting, DoNotDisturb, Busy or OutOfOffice < Xh). Note that the goal of this field is to provide information to help users decide how to communicate with a user (see also http://shortn/_wXYXtZScgh).",
        ),
    ] = None
    """
    The time when the user will either stop being committed or change commitment type (i.e. InMeeting, DoNotDisturb, Busy or OutOfOffice < Xh). Note that the goal of this field is to provide information to help users decide how to communicate with a user (see also http://shortn/_wXYXtZScgh).
    """

    event_summary: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="eventSummary"),
        pydantic.Field(alias="eventSummary", description="The summary of the corresponding event in Calendar."),
    ] = None
    """
    The summary of the corresponding event in Calendar.
    """

    in_meetings_until: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inMeetingsUntil"),
        pydantic.Field(alias="inMeetingsUntil", description="The time when the user will stop being in a meeting."),
    ] = None
    """
    The time when the user will stop being in a meeting.
    """

    next_available: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextAvailable"),
        pydantic.Field(
            alias="nextAvailable",
            description="The next time when the user will be available, i.e., when their status will be neither InMeeting, CalendarBusy, DoNotDisturb, OutsideWorkingHours, nor OutOfOffice.",
        ),
    ] = None
    """
    The next time when the user will be available, i.e., when their status will be neither InMeeting, CalendarBusy, DoNotDisturb, OutsideWorkingHours, nor OutOfOffice.
    """

    occupied_until: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="occupiedUntil"),
        pydantic.Field(
            alias="occupiedUntil",
            description="The time when the user will stop being occupied, i.e., when their status will be neither InMeeting, Busy nor DoNotDisturb.",
        ),
    ] = None
    """
    The time when the user will stop being occupied, i.e., when their status will be neither InMeeting, Busy nor DoNotDisturb.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
