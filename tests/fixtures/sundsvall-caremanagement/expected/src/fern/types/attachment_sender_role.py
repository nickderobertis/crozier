

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttachmentSenderRole(enum.StrEnum):
    """
    Who the file came from: CLIENT (applicant) or CASEWORKER (caseworker). May be null for files predating the distinction or with no clear sender.
    """

    CLIENT = "CLIENT"
    CASEWORKER = "CASEWORKER"

    def visit(self, client: typing.Callable[[], T_Result], caseworker: typing.Callable[[], T_Result]) -> T_Result:
        if self is AttachmentSenderRole.CLIENT:
            return client()
        if self is AttachmentSenderRole.CASEWORKER:
            return caseworker()
