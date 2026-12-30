

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_calendar_event_meeting_contact_dial_in_number_classes_item import (
    AssistantApiCoreTypesCalendarEventMeetingContactDialInNumberClassesItem,
)
from .assistant_api_core_types_calendar_event_meeting_contact_source import (
    AssistantApiCoreTypesCalendarEventMeetingContactSource,
)
from .assistant_api_core_types_provider import AssistantApiCoreTypesProvider


class AssistantApiCoreTypesCalendarEventMeetingContact(UniversalBaseModel):
    """
    Next id: 10
    """

    conference_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="conferenceId"),
        pydantic.Field(
            alias="conferenceId",
            description="ID that corresponds to in ConferenceData.conference_id in calendar.common.ConferenceData proto. For Meet, this is the identifier used to join a meeting via URL.",
        ),
    ] = None
    """
    ID that corresponds to in ConferenceData.conference_id in calendar.common.ConferenceData proto. For Meet, this is the identifier used to join a meeting via URL.
    """

    dial_in_number_classes: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiCoreTypesCalendarEventMeetingContactDialInNumberClassesItem]],
        FieldMetadata(alias="dialInNumberClasses"),
        pydantic.Field(alias="dialInNumberClasses"),
    ] = None
    phone_number_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="phoneNumberUri"),
        pydantic.Field(
            alias="phoneNumberUri", description='Default meeting phone number, for example: "tel:+1-475-777-1840"'
        ),
    ] = None
    """
    Default meeting phone number, for example: "tel:+1-475-777-1840"
    """

    pin_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pinNumber"),
        pydantic.Field(
            alias="pinNumber",
            description="A PIN that the participant will need to input after dialing in the conference.",
        ),
    ] = None
    """
    A PIN that the participant will need to input after dialing in the conference.
    """

    provider: typing.Optional[AssistantApiCoreTypesProvider] = pydantic.Field(default=None)
    """
    Provider info for the meeting.
    """

    region_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="regionCode"),
        pydantic.Field(alias="regionCode", description="The region code for the default meeting phone number"),
    ] = None
    """
    The region code for the default meeting phone number
    """

    source: typing.Optional[AssistantApiCoreTypesCalendarEventMeetingContactSource] = None
    universal_pin_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="universalPinNumber"),
        pydantic.Field(
            alias="universalPinNumber",
            description="The universal meeting PIN number for phone numbers in all available countries",
        ),
    ] = None
    """
    The universal meeting PIN number for phone numbers in all available countries
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL that can be used to join the meeting.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
