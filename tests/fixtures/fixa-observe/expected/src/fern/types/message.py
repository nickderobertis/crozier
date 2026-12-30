

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .role import Role


class Message(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the message
    """

    role: Role = pydantic.Field()
    """
    Role of the message sender
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Content of the message
    """

    time: typing.Optional[float] = pydantic.Field(default=None)
    """
    Time of the message
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="End time of the message"),
    ] = None
    """
    End time of the message
    """

    seconds_from_start: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="secondsFromStart"),
        pydantic.Field(alias="secondsFromStart", description="Number of seconds from the start of the call"),
    ] = None
    """
    Number of seconds from the start of the call
    """

    duration: typing.Optional[float] = pydantic.Field(default=None)
    """
    Duration of the message in seconds
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name associated with the message
    """

    result: typing.Optional[str] = pydantic.Field(default=None)
    """
    Result of the message
    """

    tool_calls: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Dict[str, typing.Any]]],
        FieldMetadata(alias="toolCalls"),
        pydantic.Field(alias="toolCalls", description="Tool calls associated with the message"),
    ] = None
    """
    Tool calls associated with the message
    """

    call_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="callId"), pydantic.Field(alias="callId", description="ID of the associated call")
    ]
    """
    ID of the associated call
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
