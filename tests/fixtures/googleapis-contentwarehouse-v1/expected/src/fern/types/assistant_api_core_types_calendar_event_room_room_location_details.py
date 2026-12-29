

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesCalendarEventRoomRoomLocationDetails(UniversalBaseModel):
    """
    Room location details. Read-only, populated on request. Next id: 8
    """

    building: typing.Optional[str] = pydantic.Field(default=None)
    """
    Building where the room is (ex: "PR55").
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    City where the room is (ex: "MTV").
    """

    floor: typing.Optional[str] = pydantic.Field(default=None)
    """
    Floor where the room is (ex: "5").
    """

    latitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    The latitude in degrees.
    """

    longitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    The longitude in degrees.
    """

    section: typing.Optional[str] = pydantic.Field(default=None)
    """
    Section in the floor (ex: "A").
    """

    simple_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="simpleName"),
        pydantic.Field(alias="simpleName", description='Room name (ex: "Shadow 5K0").'),
    ] = None
    """
    Room name (ex: "Shadow 5K0").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
