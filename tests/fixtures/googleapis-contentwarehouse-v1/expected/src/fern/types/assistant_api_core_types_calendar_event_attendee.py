

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_calendar_event_attendee_response_status import (
    AssistantApiCoreTypesCalendarEventAttendeeResponseStatus,
)


class AssistantApiCoreTypesCalendarEventAttendee(UniversalBaseModel):
    """
    Next id: 8
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Display name, present only if available."),
    ] = None
    """
    Display name, present only if available.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address of the attendee (calendar), for regular events. For +Events, this field is not populated, instead "id" is used.
    """

    given_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="givenName"),
        pydantic.Field(
            alias="givenName",
            description='Given (first) name, present only if available. This is used for generating meeting titles as given name is preferred over display (full) name (ie: "Jeff : Sundar" is better than "Jeff Dean : Sundar Pichai").',
        ),
    ] = None
    """
    Given (first) name, present only if available. This is used for generating meeting titles as given name is preferred over display (full) name (ie: "Jeff : Sundar" is better than "Jeff Dean : Sundar Pichai").
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Profile ID of the principal, for +Events. For regular events, this field is not populated, instead "email" is used.
    """

    organizer: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is this the organizer?
    """

    response_status: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCalendarEventAttendeeResponseStatus],
        FieldMetadata(alias="responseStatus"),
        pydantic.Field(alias="responseStatus", description="Attendees response status."),
    ] = None
    """
    Attendees response status.
    """

    self_: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="self"),
        pydantic.Field(alias="self", description="Is this the owner of this copy of the event?"),
    ] = None
    """
    Is this the owner of this copy of the event?
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
