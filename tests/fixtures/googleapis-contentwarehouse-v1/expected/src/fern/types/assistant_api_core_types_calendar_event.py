

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_calendar_event_attendee import AssistantApiCoreTypesCalendarEventAttendee
from .assistant_api_core_types_calendar_event_habit_status import AssistantApiCoreTypesCalendarEventHabitStatus
from .assistant_api_core_types_calendar_event_meeting_contact import AssistantApiCoreTypesCalendarEventMeetingContact
from .assistant_api_core_types_calendar_event_participation_response import (
    AssistantApiCoreTypesCalendarEventParticipationResponse,
)
from .assistant_api_core_types_calendar_event_room import AssistantApiCoreTypesCalendarEventRoom
from .assistant_api_core_types_calendar_event_visibility import AssistantApiCoreTypesCalendarEventVisibility
from .assistant_api_date_time import AssistantApiDateTime


class AssistantApiCoreTypesCalendarEvent(UniversalBaseModel):
    """
    This proto contains the information of a calendar event, including title, start time, end time, etc. LINT.IfChange(CalendarEvent) NEXT_ID: 26
    """

    attendees: typing.Optional[typing.List[AssistantApiCoreTypesCalendarEventAttendee]] = pydantic.Field(default=None)
    """
    Attendees invited to the event, usually includes also the organizer.
    """

    background_color: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="backgroundColor"),
        pydantic.Field(alias="backgroundColor", description="The background color of the event, in RGB format."),
    ] = None
    """
    The background color of the event, in RGB format.
    """

    calendar_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="calendarId"),
        pydantic.Field(alias="calendarId", description="Optional calendar containing the event."),
    ] = None
    """
    Optional calendar containing the event.
    """

    creator: typing.Optional[AssistantApiCoreTypesCalendarEventAttendee] = pydantic.Field(default=None)
    """
    The person who created this event.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional description of the event (plain text).
    """

    end: typing.Optional[AssistantApiDateTime] = pydantic.Field(default=None)
    """
    The end time of the event. Start and end time must either both be date or both be datetime. End is exclusive, ie. the first day / first second when the event is over.
    """

    event_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="eventId"),
        pydantic.Field(
            alias="eventId",
            description="Optional event id provided by assistant server. Needs to be unique, at least on a per-user and calendar level, ideally globally unique. If none is given, the server will assign an id.",
        ),
    ] = None
    """
    Optional event id provided by assistant server. Needs to be unique, at least on a per-user and calendar level, ideally globally unique. If none is given, the server will assign an id.
    """

    flair_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="flairName"),
        pydantic.Field(
            alias="flairName",
            description="The flair name, calculated according to the event title (go/as-cal-flair). With the flair name, background images can be got from gstatic (go/scs): https://ssl.gstatic.com/tmly/f8944938hffheth4ew890ht4i8/flairs/",
        ),
    ] = None
    """
    The flair name, calculated according to the event title (go/as-cal-flair). With the flair name, background images can be got from gstatic (go/scs): https://ssl.gstatic.com/tmly/f8944938hffheth4ew890ht4i8/flairs/
    """

    foreground_color: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="foregroundColor"),
        pydantic.Field(alias="foregroundColor", description="The foreground color of the event, in RGB format."),
    ] = None
    """
    The foreground color of the event, in RGB format.
    """

    guests_can_invite_others: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="guestsCanInviteOthers"),
        pydantic.Field(alias="guestsCanInviteOthers", description="Whether the guests can invite other guests."),
    ] = None
    """
    Whether the guests can invite other guests.
    """

    guests_can_modify: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="guestsCanModify"),
        pydantic.Field(alias="guestsCanModify", description="Whether the guests can modify the event."),
    ] = None
    """
    Whether the guests can modify the event.
    """

    guests_can_see_guests: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="guestsCanSeeGuests"),
        pydantic.Field(
            alias="guestsCanSeeGuests",
            description="Whether the guests of the event can be seen. If false, the user is reported as the only attendee to the event, even though there may be more attendees.",
        ),
    ] = None
    """
    Whether the guests of the event can be seen. If false, the user is reported as the only attendee to the event, even though there may be more attendees.
    """

    habit_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="habitId"),
        pydantic.Field(alias="habitId", description="Optional id of the Habit (Calendar Goal) this event is linked to"),
    ] = None
    """
    Optional id of the Habit (Calendar Goal) this event is linked to
    """

    habit_status: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCalendarEventHabitStatus],
        FieldMetadata(alias="habitStatus"),
        pydantic.Field(alias="habitStatus", description="Optional status for this habit event instance."),
    ] = None
    """
    Optional status for this habit event instance.
    """

    html_link: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="htmlLink"),
        pydantic.Field(alias="htmlLink", description="Absolute link to this event in the Calendar web UI."),
    ] = None
    """
    Absolute link to this event in the Calendar web UI.
    """

    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional location of the event (plain text).
    """

    meeting_contacts: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiCoreTypesCalendarEventMeetingContact]],
        FieldMetadata(alias="meetingContacts"),
        pydantic.Field(alias="meetingContacts"),
    ] = None
    organizer: typing.Optional[AssistantApiCoreTypesCalendarEventAttendee] = pydantic.Field(default=None)
    """
    The organizer of this event.
    """

    other_attendees_excluded: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="otherAttendeesExcluded"),
        pydantic.Field(
            alias="otherAttendeesExcluded",
            description="Whether not all attendees are included in the attendee list. This is set when the attendees list has been truncated (e.g., when the number of attendees is beyond the maxAttendees limitation).",
        ),
    ] = None
    """
    Whether not all attendees are included in the attendee list. This is set when the attendees list has been truncated (e.g., when the number of attendees is beyond the maxAttendees limitation).
    """

    participation_response: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCalendarEventParticipationResponse],
        FieldMetadata(alias="participationResponse"),
        pydantic.Field(
            alias="participationResponse",
            description="The user's response (the owner of this copy of the event) to this event.",
        ),
    ] = None
    """
    The user's response (the owner of this copy of the event) to this event.
    """

    recurring_event_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="recurringEventId"),
        pydantic.Field(
            alias="recurringEventId",
            description="If this is an instance of a recurring event, recurring_event_id identifies the recurring series as a whole.",
        ),
    ] = None
    """
    If this is an instance of a recurring event, recurring_event_id identifies the recurring series as a whole.
    """

    rooms: typing.Optional[typing.List[AssistantApiCoreTypesCalendarEventRoom]] = pydantic.Field(default=None)
    """
    Meeting rooms associated to this event.
    """

    start: typing.Optional[AssistantApiDateTime] = pydantic.Field(default=None)
    """
    The start time of the event. This event is an all-day event if start has no time_of_day.
    """

    summary: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the event.
    """

    visibility: typing.Optional[AssistantApiCoreTypesCalendarEventVisibility] = pydantic.Field(default=None)
    """
    Optional visibility of the event.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
