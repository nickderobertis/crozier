

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_calendar_event_room_room_location_details import (
    AssistantApiCoreTypesCalendarEventRoomRoomLocationDetails,
)


class AssistantApiCoreTypesCalendarEventRoom(UniversalBaseModel):
    """
    A room that is available for a potential meeting or has been booked for a scheduled meeting. Next id: 4
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Room email that identifies the room and is used to book it.
    """

    location_details: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCalendarEventRoomRoomLocationDetails],
        FieldMetadata(alias="locationDetails"),
        pydantic.Field(
            alias="locationDetails", description="Additional room details. Read-only, populated on request."
        ),
    ] = None
    """
    Additional room details. Read-only, populated on request.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Room name (ex: "MTV-PR55-5-A-Shadow 5K0 (13) GVC (No external guests)").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
