

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tool_type import ToolType


class ToolCall(UniversalBaseModel):
    """
    A predicted server-side `ToolCall` returned from the model.

    This message contains information about a tool that the model wants to invoke.
    The client is NOT expected to execute this `ToolCall`. Instead, the
    client should pass this `ToolCall` back to the API in a subsequent turn
    within a `Content` message, along with the corresponding `ToolResponse`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the tool call. The server returns the tool response with the matching `id`.
    """

    tool_type: typing_extensions.Annotated[
        typing.Optional[ToolType],
        FieldMetadata(alias="toolType"),
        pydantic.Field(alias="toolType", description="The type of tool that was called."),
    ] = None
    """
    The type of tool that was called.
    """

    args: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The tool call arguments. Example: {"arg1": "value1", "arg2": "value2"}.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
