

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClientComplianceDataType(enum.StrEnum):
    """
    Type of the client
    """

    ANTHROPIC = "anthropic"
    CURSOR = "cursor"
    ROOCODE = "roocode"
    VSCODE = "vscode"
    WINDSURF = "windsurf"
    GENERIC = "generic"

    def visit(
        self,
        anthropic: typing.Callable[[], T_Result],
        cursor: typing.Callable[[], T_Result],
        roocode: typing.Callable[[], T_Result],
        vscode: typing.Callable[[], T_Result],
        windsurf: typing.Callable[[], T_Result],
        generic: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClientComplianceDataType.ANTHROPIC:
            return anthropic()
        if self is ClientComplianceDataType.CURSOR:
            return cursor()
        if self is ClientComplianceDataType.ROOCODE:
            return roocode()
        if self is ClientComplianceDataType.VSCODE:
            return vscode()
        if self is ClientComplianceDataType.WINDSURF:
            return windsurf()
        if self is ClientComplianceDataType.GENERIC:
            return generic()
