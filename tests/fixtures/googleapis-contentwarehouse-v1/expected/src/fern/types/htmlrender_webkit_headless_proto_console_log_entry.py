

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_console_log_entry_message_level import (
    HtmlrenderWebkitHeadlessProtoConsoleLogEntryMessageLevel,
)
from .htmlrender_webkit_headless_proto_script_stack_frame import HtmlrenderWebkitHeadlessProtoScriptStackFrame


class HtmlrenderWebkitHeadlessProtoConsoleLogEntry(UniversalBaseModel):
    """
    ConsoleLogEntry message stores messages logged by the renderer to the console. Typically error messages related to JS execution, parsing, any CSS errors, etc are logged by the renderer to the console. Next id: 7.
    """

    line_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lineNumber"),
        pydantic.Field(alias="lineNumber", description="Line number of the document which caused an error."),
    ] = None
    """
    Line number of the document which caused an error.
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Message which indicates the nature of the error. e.g. parse error, reference error (happens when javascript functions or variables are not resolvable) etc.
    """

    message_level: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoConsoleLogEntryMessageLevel],
        FieldMetadata(alias="messageLevel"),
        pydantic.Field(alias="messageLevel", description="message level"),
    ] = None
    """
    message level
    """

    source_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceUrl"),
        pydantic.Field(alias="sourceUrl", description="The url of the document which has the error."),
    ] = None
    """
    The url of the document which has the error.
    """

    stack_trace: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoScriptStackFrame]],
        FieldMetadata(alias="stackTrace"),
        pydantic.Field(
            alias="stackTrace",
            description="Stack trace which functions were called when generating the console log. The first frame is the innermost one.",
        ),
    ] = None
    """
    Stack trace which functions were called when generating the console log. The first frame is the innermost one.
    """

    timestamp: typing.Optional[float] = pydantic.Field(default=None)
    """
    Wall time (s) when the log entry was recorded
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
