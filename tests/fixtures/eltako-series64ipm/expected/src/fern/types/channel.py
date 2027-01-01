

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Channel(UniversalBaseModel):
    """
    Represents a channel within a matter device. A channel is a logical grouping of characteristics that are related to each other.
    """

    enabled: bool = pydantic.Field()
    """
    Indicates whether the channel is enabled or not
    """

    endpoint_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endpointId"),
        pydantic.Field(
            alias="endpointId",
            description="Represents the matter endpoint ID (part of the address within the matter network)",
        ),
    ] = None
    """
    Represents the matter endpoint ID (part of the address within the matter network)
    """

    feature: typing.Optional[str] = pydantic.Field(default=None)
    """
    Feature for matter generic switch
    """

    identifier: str = pydantic.Field()
    """
    Represents the characteristic identifier within this mapping
    """

    start_up_current_level: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startUpCurrentLevel"),
        pydantic.Field(
            alias="startUpCurrentLevel",
            description='This is a Matter specific value. It can also be set using the Matter API.\nIt is the level the device should have on startup.\nThe following values are supported:\n  - "null": start device with previous value\n  - 0: start device with lowest permitted level of the device\n  - 1-254: start device with given level',
        ),
    ] = None
    """
    This is a Matter specific value. It can also be set using the Matter API.
    It is the level the device should have on startup.
    The following values are supported:
      - "null": start device with previous value
      - 0: start device with lowest permitted level of the device
      - 1-254: start device with given level
    """

    start_up_on_off: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startUpOnOff"),
        pydantic.Field(
            alias="startUpOnOff",
            description='This is a Matter specific value. It can also be set using the Matter API.\nThe following values are supported:\n  - "null": start with the previous value\n  - 0: start switched off\n  - 1: start switched on\n  - 2: start with the opposite of the previous value (toggle)',
        ),
    ] = None
    """
    This is a Matter specific value. It can also be set using the Matter API.
    The following values are supported:
      - "null": start with the previous value
      - 0: start switched off
      - 1: start switched on
      - 2: start with the opposite of the previous value (toggle)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
