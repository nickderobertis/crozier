

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubjectAccessRequestRequestType(enum.StrEnum):
    """
    <code>delete</code> - Removes all data within an account that is associated to the identifier defined in the identifier field.
    <br>
    <code>access</code> - Finds all data stored in Optimizely systems associated to the identifier defined in the identifier field and exports it to an AWS S3 bucket for you to access.
    """

    ACCESS = "access"
    DELETE = "delete"

    def visit(self, access: typing.Callable[[], T_Result], delete: typing.Callable[[], T_Result]) -> T_Result:
        if self is SubjectAccessRequestRequestType.ACCESS:
            return access()
        if self is SubjectAccessRequestRequestType.DELETE:
            return delete()
