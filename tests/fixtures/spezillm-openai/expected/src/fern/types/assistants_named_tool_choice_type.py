

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantsNamedToolChoiceType(enum.StrEnum):
    """
    The type of the tool. If type is `function`, the function name must be set
    """

    FUNCTION = "function"
    CODE_INTERPRETER = "code_interpreter"
    FILE_SEARCH = "file_search"

    def visit(
        self,
        function: typing.Callable[[], T_Result],
        code_interpreter: typing.Callable[[], T_Result],
        file_search: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantsNamedToolChoiceType.FUNCTION:
            return function()
        if self is AssistantsNamedToolChoiceType.CODE_INTERPRETER:
            return code_interpreter()
        if self is AssistantsNamedToolChoiceType.FILE_SEARCH:
            return file_search()
