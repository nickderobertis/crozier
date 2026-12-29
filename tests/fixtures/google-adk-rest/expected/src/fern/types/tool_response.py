

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tool_type import ToolType


class ToolResponse(UniversalBaseModel):
    """
    The output from a server-side `ToolCall` execution.

    This message contains the results of a tool invocation that was initiated by a
    `ToolCall` from the model. The client should pass this `ToolResponse` back to
    the API in a subsequent turn within a `Content` message, along with the
    corresponding `ToolCall`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The identifier of the tool call this response is for.
    """

    tool_type: typing_extensions.Annotated[
        typing.Optional[ToolType],
        FieldMetadata(alias="toolType"),
        pydantic.Field(
            alias="toolType",
            description="The type of tool that was called, matching the tool_type in the corresponding ToolCall.",
        ),
    ] = None
    """
    The type of tool that was called, matching the tool_type in the corresponding ToolCall.
    """

    response: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The tool response.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
