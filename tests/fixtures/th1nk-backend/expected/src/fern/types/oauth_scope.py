

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    WRITE_FEEDBACK = "write:feedback"
    """
    Scope to enable users to write feedback
    """

    READ_FEEDBACK = "read:feedback"
    """
    Scope to enable users to read feedback
    """

    WRITE_CONVERTER = "write:converter"
    """
    Scope to enable users to write converter requests
    """

    READ_CONVERTER = "read:converter"
    """
    Scope to enable users to read converter requests
    """

    WRITE_TABLESTRUCTURE = "write:tablestructure"
    """
    Scope to enable users to write table structures
    """

    READ_TABLESTRUCTURE = "read:tablestructure"
    """
    Scope to enable users to read table structures
    """

    def visit(
        self,
        write_feedback: typing.Callable[[], T_Result],
        read_feedback: typing.Callable[[], T_Result],
        write_converter: typing.Callable[[], T_Result],
        read_converter: typing.Callable[[], T_Result],
        write_tablestructure: typing.Callable[[], T_Result],
        read_tablestructure: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.WRITE_FEEDBACK:
            return write_feedback()
        if self is OauthScope.READ_FEEDBACK:
            return read_feedback()
        if self is OauthScope.WRITE_CONVERTER:
            return write_converter()
        if self is OauthScope.READ_CONVERTER:
            return read_converter()
        if self is OauthScope.WRITE_TABLESTRUCTURE:
            return write_tablestructure()
        if self is OauthScope.READ_TABLESTRUCTURE:
            return read_tablestructure()
