

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubjectAccessRequestInternalRequestType(enum.StrEnum):
    """
    Subject Access Request Request Type
    """

    ACCESS = "access"
    DELETE = "delete"

    def visit(self, access: typing.Callable[[], T_Result], delete: typing.Callable[[], T_Result]) -> T_Result:
        if self is SubjectAccessRequestInternalRequestType.ACCESS:
            return access()
        if self is SubjectAccessRequestInternalRequestType.DELETE:
            return delete()
