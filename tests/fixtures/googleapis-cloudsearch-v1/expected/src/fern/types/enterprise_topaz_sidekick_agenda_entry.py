

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_agenda_entry_chronology import EnterpriseTopazSidekickAgendaEntryChronology
from .enterprise_topaz_sidekick_agenda_entry_current_user_attending_status import (
    EnterpriseTopazSidekickAgendaEntryCurrentUserAttendingStatus,
)
from .enterprise_topaz_sidekick_common_document import EnterpriseTopazSidekickCommonDocument
from .enterprise_topaz_sidekick_person import EnterpriseTopazSidekickPerson


class EnterpriseTopazSidekickAgendaEntry(UniversalBaseModel):
    """
    An AgendaEntry, e.g., a Calendar Event.
    """

    agenda_item_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agendaItemUrl"),
        pydantic.Field(alias="agendaItemUrl", description="URL of the agenda item."),
    ] = None
    """
    URL of the agenda item.
    """

    chronology: typing.Optional[EnterpriseTopazSidekickAgendaEntryChronology] = pydantic.Field(default=None)
    """
    The chronology from the present.
    """

    creator: typing.Optional[EnterpriseTopazSidekickPerson] = pydantic.Field(default=None)
    """
    Person who created the event.
    """

    current_user_attending_status: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickAgendaEntryCurrentUserAttendingStatus],
        FieldMetadata(alias="currentUserAttendingStatus"),
        pydantic.Field(
            alias="currentUserAttendingStatus",
            description="Attendance status for the current user making the request. This is a convenience data member in order to avoid figuring out the same by iterating the invitee list above on the caller side.",
        ),
    ] = None
    """
    Attendance status for the current user making the request. This is a convenience data member in order to avoid figuring out the same by iterating the invitee list above on the caller side.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the agenda item (i.e., typically, summary in calendar event).
    """

    document: typing.Optional[typing.List[EnterpriseTopazSidekickCommonDocument]] = pydantic.Field(default=None)
    """
    Items related to the current AgendaEntry. E.g., related drive/mail/groups documents.
    """

    end_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endDate"),
        pydantic.Field(alias="endDate", description='End date "Friday, August 26" in the user\'s timezone.'),
    ] = None
    """
    End date "Friday, August 26" in the user's timezone.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="End time (HH:mm) in the user's timezone."),
    ] = None
    """
    End time (HH:mm) in the user's timezone.
    """

    end_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTimeMs"),
        pydantic.Field(alias="endTimeMs", description="End time in milliseconds"),
    ] = None
    """
    End time in milliseconds
    """

    event_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="eventId"),
        pydantic.Field(alias="eventId", description="Event id provided by Calendar API."),
    ] = None
    """
    Event id provided by Calendar API.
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
            description="Whether the guests of the event can be seen. If false, the user is going to be reported as the only attendee to the meeting, even though there may be more attendees.",
        ),
    ] = None
    """
    Whether the guests of the event can be seen. If false, the user is going to be reported as the only attendee to the meeting, even though there may be more attendees.
    """

    hangout_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hangoutId"),
        pydantic.Field(alias="hangoutId", description="Hangout meeting identifier."),
    ] = None
    """
    Hangout meeting identifier.
    """

    hangout_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hangoutUrl"),
        pydantic.Field(alias="hangoutUrl", description="Absolute URL for the Hangout meeting."),
    ] = None
    """
    Absolute URL for the Hangout meeting.
    """

    invitee: typing.Optional[typing.List[EnterpriseTopazSidekickPerson]] = pydantic.Field(default=None)
    """
    People attending the meeting.
    """

    is_all_day: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAllDay"),
        pydantic.Field(alias="isAllDay", description="Whether the entry lasts all day."),
    ] = None
    """
    Whether the entry lasts all day.
    """

    last_modification_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastModificationTimeMs"),
        pydantic.Field(alias="lastModificationTimeMs", description="Last time the event was modified."),
    ] = None
    """
    Last time the event was modified.
    """

    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    Agenda item location.
    """

    notify_to_user: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="notifyToUser"),
        pydantic.Field(alias="notifyToUser", description="Whether this should be notified to the user."),
    ] = None
    """
    Whether this should be notified to the user.
    """

    other_attendees_excluded: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="otherAttendeesExcluded"),
        pydantic.Field(
            alias="otherAttendeesExcluded",
            description="Whether guest list is not returned because number of attendees is too large.",
        ),
    ] = None
    """
    Whether guest list is not returned because number of attendees is too large.
    """

    requester_is_owner: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="requesterIsOwner"),
        pydantic.Field(alias="requesterIsOwner", description="Whether the requester is the owner of the agenda entry."),
    ] = None
    """
    Whether the requester is the owner of the agenda entry.
    """

    show_full_event_details_to_use: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showFullEventDetailsToUse"),
        pydantic.Field(
            alias="showFullEventDetailsToUse",
            description="Whether the details of this entry should be displayed to the user.",
        ),
    ] = None
    """
    Whether the details of this entry should be displayed to the user.
    """

    start_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startDate"),
        pydantic.Field(alias="startDate", description='Start date "Friday, August 26" in the user\'s timezone.'),
    ] = None
    """
    Start date "Friday, August 26" in the user's timezone.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="Start time (HH:mm) in the user's timezone."),
    ] = None
    """
    Start time (HH:mm) in the user's timezone.
    """

    start_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimeMs"),
        pydantic.Field(alias="startTimeMs", description="Start time in milliseconds."),
    ] = None
    """
    Start time in milliseconds.
    """

    time_zone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeZone"),
        pydantic.Field(alias="timeZone", description="User's calendar timezone;"),
    ] = None
    """
    User's calendar timezone;
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the agenda item.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickAgendaEntry)
