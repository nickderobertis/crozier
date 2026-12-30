

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_person import EnterpriseTopazSidekickPerson
from .enterprise_topaz_sidekick_scheduled_meeting import EnterpriseTopazSidekickScheduledMeeting
from .enterprise_topaz_sidekick_time_slot import EnterpriseTopazSidekickTimeSlot


class EnterpriseTopazSidekickFindMeetingTimeCardProto(UniversalBaseModel):
    """
    Response to find meeting time among a set of people.
    """

    common_available_time_slots: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazSidekickTimeSlot]],
        FieldMetadata(alias="commonAvailableTimeSlots"),
        pydantic.Field(alias="commonAvailableTimeSlots", description="Slots when all attendees have availability."),
    ] = None
    """
    Slots when all attendees have availability.
    """

    invitees: typing.Optional[typing.List[EnterpriseTopazSidekickPerson]] = pydantic.Field(default=None)
    """
    Invitees to the event.
    """

    requester: typing.Optional[EnterpriseTopazSidekickPerson] = pydantic.Field(default=None)
    """
    Requester.
    """

    scheduled_meeting: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickScheduledMeeting],
        FieldMetadata(alias="scheduledMeeting"),
        pydantic.Field(alias="scheduledMeeting", description="Details about the scheduled meeting, if one exists."),
    ] = None
    """
    Details about the scheduled meeting, if one exists.
    """

    skipped_invitees: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazSidekickPerson]],
        FieldMetadata(alias="skippedInvitees"),
        pydantic.Field(
            alias="skippedInvitees",
            description="Invitees that have been skipped in the computation, most likely because they are groups.",
        ),
    ] = None
    """
    Invitees that have been skipped in the computation, most likely because they are groups.
    """

    time_boundaries: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickTimeSlot],
        FieldMetadata(alias="timeBoundaries"),
        pydantic.Field(
            alias="timeBoundaries", description="Min and max timestamp used to find a common available timeslot."
        ),
    ] = None
    """
    Min and max timestamp used to find a common available timeslot.
    """

    timezone_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timezoneId"),
        pydantic.Field(alias="timezoneId", description="Timezone ID."),
    ] = None
    """
    Timezone ID.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
