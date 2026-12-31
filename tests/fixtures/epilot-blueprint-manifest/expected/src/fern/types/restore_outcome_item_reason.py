

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RestoreOutcomeItemReason(enum.StrEnum):
    """
    Only set when `action == skip`.
    """

    MODIFIED = "modified"
    DELETE_UNSUPPORTED = "delete_unsupported"
    HEURISTIC_MATCH = "heuristic_match"
    CO_OWNED = "co_owned"
    DEPENDENCY_PROTECTED = "dependency_protected"
    ALREADY_DELETED = "already_deleted"
    NON_REVERTIBLE = "non_revertible"

    def visit(
        self,
        modified: typing.Callable[[], T_Result],
        delete_unsupported: typing.Callable[[], T_Result],
        heuristic_match: typing.Callable[[], T_Result],
        co_owned: typing.Callable[[], T_Result],
        dependency_protected: typing.Callable[[], T_Result],
        already_deleted: typing.Callable[[], T_Result],
        non_revertible: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RestoreOutcomeItemReason.MODIFIED:
            return modified()
        if self is RestoreOutcomeItemReason.DELETE_UNSUPPORTED:
            return delete_unsupported()
        if self is RestoreOutcomeItemReason.HEURISTIC_MATCH:
            return heuristic_match()
        if self is RestoreOutcomeItemReason.CO_OWNED:
            return co_owned()
        if self is RestoreOutcomeItemReason.DEPENDENCY_PROTECTED:
            return dependency_protected()
        if self is RestoreOutcomeItemReason.ALREADY_DELETED:
            return already_deleted()
        if self is RestoreOutcomeItemReason.NON_REVERTIBLE:
            return non_revertible()
