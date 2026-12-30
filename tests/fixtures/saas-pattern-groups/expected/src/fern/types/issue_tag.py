

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IssueTag(enum.StrEnum):
    """
    The tag identifying the type of parse issue
    """

    POINTER = "Pointer"
    UNEXPECTED = "Unexpected"
    MISSING = "Missing"
    COMPOSITE = "Composite"
    REFINEMENT = "Refinement"
    TRANSFORMATION = "Transformation"
    TYPE = "Type"
    FORBIDDEN = "Forbidden"

    def visit(
        self,
        pointer: typing.Callable[[], T_Result],
        unexpected: typing.Callable[[], T_Result],
        missing: typing.Callable[[], T_Result],
        composite: typing.Callable[[], T_Result],
        refinement: typing.Callable[[], T_Result],
        transformation: typing.Callable[[], T_Result],
        type: typing.Callable[[], T_Result],
        forbidden: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IssueTag.POINTER:
            return pointer()
        if self is IssueTag.UNEXPECTED:
            return unexpected()
        if self is IssueTag.MISSING:
            return missing()
        if self is IssueTag.COMPOSITE:
            return composite()
        if self is IssueTag.REFINEMENT:
            return refinement()
        if self is IssueTag.TRANSFORMATION:
            return transformation()
        if self is IssueTag.TYPE:
            return type()
        if self is IssueTag.FORBIDDEN:
            return forbidden()
