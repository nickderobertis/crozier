

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiProactiveOutputUserMatchProactive(enum.StrEnum):
    """
    Settings for displaying personal data on proactive surfaces with face match capability.
    """

    UNKNOWN_USER_MATCH_PROACTIVE = "UNKNOWN_USER_MATCH_PROACTIVE"
    NEVER_SHOW = "NEVER_SHOW"
    ONLY_SHOW_ON_USER_MATCH = "ONLY_SHOW_ON_USER_MATCH"
    ALWAYS_SHOW = "ALWAYS_SHOW"

    def visit(
        self,
        unknown_user_match_proactive: typing.Callable[[], T_Result],
        never_show: typing.Callable[[], T_Result],
        only_show_on_user_match: typing.Callable[[], T_Result],
        always_show: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiProactiveOutputUserMatchProactive.UNKNOWN_USER_MATCH_PROACTIVE:
            return unknown_user_match_proactive()
        if self is AssistantApiProactiveOutputUserMatchProactive.NEVER_SHOW:
            return never_show()
        if self is AssistantApiProactiveOutputUserMatchProactive.ONLY_SHOW_ON_USER_MATCH:
            return only_show_on_user_match()
        if self is AssistantApiProactiveOutputUserMatchProactive.ALWAYS_SHOW:
            return always_show()
