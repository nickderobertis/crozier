

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HtmlrenderWebkitHeadlessProtoScriptStackFrame(UniversalBaseModel):
    """
    Describes a script stack frame.
    """

    column_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="columnNumber"),
        pydantic.Field(alias="columnNumber", description="The current column number for the stack frame."),
    ] = None
    """
    The current column number for the stack frame.
    """

    function_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="functionName"),
        pydantic.Field(alias="functionName", description="The function name of the stack frame."),
    ] = None
    """
    The function name of the stack frame.
    """

    line_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lineNumber"),
        pydantic.Field(alias="lineNumber", description="The current line number for the stack frame."),
    ] = None
    """
    The current line number for the stack frame.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL of the script being executed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
