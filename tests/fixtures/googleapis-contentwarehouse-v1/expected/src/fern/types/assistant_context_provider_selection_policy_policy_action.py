

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantContextProviderSelectionPolicyPolicyAction(enum.StrEnum):
    """
    Result of applying the policy.
    """

    UNSET_ACTION = "UNSET_ACTION"
    BOOST_TO_WIN_ACTION = "BOOST_TO_WIN_ACTION"
    SUPPRESS_TO_INVALIDATE_ACTION = "SUPPRESS_TO_INVALIDATE_ACTION"

    def visit(
        self,
        unset_action: typing.Callable[[], T_Result],
        boost_to_win_action: typing.Callable[[], T_Result],
        suppress_to_invalidate_action: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantContextProviderSelectionPolicyPolicyAction.UNSET_ACTION:
            return unset_action()
        if self is AssistantContextProviderSelectionPolicyPolicyAction.BOOST_TO_WIN_ACTION:
            return boost_to_win_action()
        if self is AssistantContextProviderSelectionPolicyPolicyAction.SUPPRESS_TO_INVALIDATE_ACTION:
            return suppress_to_invalidate_action()
