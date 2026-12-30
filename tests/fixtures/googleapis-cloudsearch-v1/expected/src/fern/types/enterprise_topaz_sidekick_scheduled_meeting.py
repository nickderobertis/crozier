

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_time_slot import EnterpriseTopazSidekickTimeSlot


class EnterpriseTopazSidekickScheduledMeeting(UniversalBaseModel):
    """
    Details about scheduled meetings.
    """

    meeting_location: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="meetingLocation"),
        pydantic.Field(alias="meetingLocation", description="The meeting location."),
    ] = None
    """
    The meeting location.
    """

    meeting_time: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickTimeSlot],
        FieldMetadata(alias="meetingTime"),
        pydantic.Field(alias="meetingTime", description="The meeting time slot."),
    ] = None
    """
    The meeting time slot.
    """

    meeting_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="meetingTitle"),
        pydantic.Field(alias="meetingTitle", description="The meeting title."),
    ] = None
    """
    The meeting title.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
