

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsSpeechOutputSettingsSpeechOutput(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    VERBOSE = "VERBOSE"
    MIN_VERBOSITY = "MIN_VERBOSITY"
    HANDS_FREE_ONLY = "HANDS_FREE_ONLY"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        verbose: typing.Callable[[], T_Result],
        min_verbosity: typing.Callable[[], T_Result],
        hands_free_only: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsSpeechOutputSettingsSpeechOutput.UNSPECIFIED:
            return unspecified()
        if self is AssistantApiSettingsSpeechOutputSettingsSpeechOutput.VERBOSE:
            return verbose()
        if self is AssistantApiSettingsSpeechOutputSettingsSpeechOutput.MIN_VERBOSITY:
            return min_verbosity()
        if self is AssistantApiSettingsSpeechOutputSettingsSpeechOutput.HANDS_FREE_ONLY:
            return hands_free_only()
