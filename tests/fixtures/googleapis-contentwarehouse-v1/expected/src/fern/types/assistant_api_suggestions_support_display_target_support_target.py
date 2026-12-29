

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSuggestionsSupportDisplayTargetSupportTarget(enum.StrEnum):
    """
    Display target that is supported.
    """

    DEFAULT = "DEFAULT"
    NGA_INPUT_PLATE = "NGA_INPUT_PLATE"
    CONVERSATION_STARTERS = "CONVERSATION_STARTERS"
    QUICK_ACTIONS = "QUICK_ACTIONS"
    TACTILE_ASSISTANT_SUGGESTS = "TACTILE_ASSISTANT_SUGGESTS"
    TACTILE_MY_ACTIONS = "TACTILE_MY_ACTIONS"
    TRY_SAYING = "TRY_SAYING"
    RICH_SUGGESTIONS = "RICH_SUGGESTIONS"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        nga_input_plate: typing.Callable[[], T_Result],
        conversation_starters: typing.Callable[[], T_Result],
        quick_actions: typing.Callable[[], T_Result],
        tactile_assistant_suggests: typing.Callable[[], T_Result],
        tactile_my_actions: typing.Callable[[], T_Result],
        try_saying: typing.Callable[[], T_Result],
        rich_suggestions: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSuggestionsSupportDisplayTargetSupportTarget.DEFAULT:
            return default()
        if self is AssistantApiSuggestionsSupportDisplayTargetSupportTarget.NGA_INPUT_PLATE:
            return nga_input_plate()
        if self is AssistantApiSuggestionsSupportDisplayTargetSupportTarget.CONVERSATION_STARTERS:
            return conversation_starters()
        if self is AssistantApiSuggestionsSupportDisplayTargetSupportTarget.QUICK_ACTIONS:
            return quick_actions()
        if self is AssistantApiSuggestionsSupportDisplayTargetSupportTarget.TACTILE_ASSISTANT_SUGGESTS:
            return tactile_assistant_suggests()
        if self is AssistantApiSuggestionsSupportDisplayTargetSupportTarget.TACTILE_MY_ACTIONS:
            return tactile_my_actions()
        if self is AssistantApiSuggestionsSupportDisplayTargetSupportTarget.TRY_SAYING:
            return try_saying()
        if self is AssistantApiSuggestionsSupportDisplayTargetSupportTarget.RICH_SUGGESTIONS:
            return rich_suggestions()
