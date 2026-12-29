

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubjectAccessRequestInternalIdentifierType(enum.StrEnum):
    """
    Subject Access Request Identifier Type
    """

    EMAIL = "email"
    OPTIMIZELY_END_USER_ID = "optimizely_end_user_id"
    DCP_ID = "dcp_id"
    FULLSTACK_ID = "fullstack_id"
    OTHER = "other"

    def visit(
        self,
        email: typing.Callable[[], T_Result],
        optimizely_end_user_id: typing.Callable[[], T_Result],
        dcp_id: typing.Callable[[], T_Result],
        fullstack_id: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubjectAccessRequestInternalIdentifierType.EMAIL:
            return email()
        if self is SubjectAccessRequestInternalIdentifierType.OPTIMIZELY_END_USER_ID:
            return optimizely_end_user_id()
        if self is SubjectAccessRequestInternalIdentifierType.DCP_ID:
            return dcp_id()
        if self is SubjectAccessRequestInternalIdentifierType.FULLSTACK_ID:
            return fullstack_id()
        if self is SubjectAccessRequestInternalIdentifierType.OTHER:
            return other()
