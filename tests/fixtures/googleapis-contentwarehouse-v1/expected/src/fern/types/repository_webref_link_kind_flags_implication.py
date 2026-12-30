

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefLinkKindFlagsImplication(enum.StrEnum):
    NO_IMPLICATION = "NO_IMPLICATION"
    IMPLIED_BY = "IMPLIED_BY"
    IMPLIES = "IMPLIES"
    BIDIRECTIONAL_IMPLICATION = "BIDIRECTIONAL_IMPLICATION"
    UNDERMERGED = "UNDERMERGED"

    def visit(
        self,
        no_implication: typing.Callable[[], T_Result],
        implied_by: typing.Callable[[], T_Result],
        implies: typing.Callable[[], T_Result],
        bidirectional_implication: typing.Callable[[], T_Result],
        undermerged: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefLinkKindFlagsImplication.NO_IMPLICATION:
            return no_implication()
        if self is RepositoryWebrefLinkKindFlagsImplication.IMPLIED_BY:
            return implied_by()
        if self is RepositoryWebrefLinkKindFlagsImplication.IMPLIES:
            return implies()
        if self is RepositoryWebrefLinkKindFlagsImplication.BIDIRECTIONAL_IMPLICATION:
            return bidirectional_implication()
        if self is RepositoryWebrefLinkKindFlagsImplication.UNDERMERGED:
            return undermerged()
