

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubjectAccessRequestInternalDataType(enum.StrEnum):
    """
    Subject Access Request Data Type
    """

    USER = "user"
    VISITOR = "visitor"

    def visit(self, user: typing.Callable[[], T_Result], visitor: typing.Callable[[], T_Result]) -> T_Result:
        if self is SubjectAccessRequestInternalDataType.USER:
            return user()
        if self is SubjectAccessRequestInternalDataType.VISITOR:
            return visitor()
