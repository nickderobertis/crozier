

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProposalRole(enum.StrEnum):
    PRINCIPAL_INVESTIGATOR = "Principal Investigator"
    CO_INVESTIGATOR = "Co-Investigator"

    def visit(
        self, principal_investigator: typing.Callable[[], T_Result], co_investigator: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ProposalRole.PRINCIPAL_INVESTIGATOR:
            return principal_investigator()
        if self is ProposalRole.CO_INVESTIGATOR:
            return co_investigator()
