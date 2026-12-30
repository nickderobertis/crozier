

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsSemanticInterpretationIntentQueryLinkKindFlagsResolution(enum.StrEnum):
    """
    Has not been useful since at least 2015 (before this was logged).
    """

    NO_RESOLUTION = "NO_RESOLUTION"
    MAY_BE_RESOLVED_FROM = "MAY_BE_RESOLVED_FROM"
    MAY_RESOLVE_TO = "MAY_RESOLVE_TO"
    RESOLVED_FROM = "RESOLVED_FROM"
    RESOLVES_TO = "RESOLVES_TO"

    def visit(
        self,
        no_resolution: typing.Callable[[], T_Result],
        may_be_resolved_from: typing.Callable[[], T_Result],
        may_resolve_to: typing.Callable[[], T_Result],
        resolved_from: typing.Callable[[], T_Result],
        resolves_to: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsResolution.NO_RESOLUTION:
            return no_resolution()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsResolution.MAY_BE_RESOLVED_FROM:
            return may_be_resolved_from()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsResolution.MAY_RESOLVE_TO:
            return may_resolve_to()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsResolution.RESOLVED_FROM:
            return resolved_from()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsResolution.RESOLVES_TO:
            return resolves_to()
