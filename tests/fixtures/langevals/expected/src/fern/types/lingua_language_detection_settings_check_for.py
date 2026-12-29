

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LinguaLanguageDetectionSettingsCheckFor(enum.StrEnum):
    """
    What should be checked
    """

    INPUT_MATCHES_OUTPUT = "input_matches_output"
    OUTPUT_MATCHES_LANGUAGE = "output_matches_language"

    def visit(
        self,
        input_matches_output: typing.Callable[[], T_Result],
        output_matches_language: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LinguaLanguageDetectionSettingsCheckFor.INPUT_MATCHES_OUTPUT:
            return input_matches_output()
        if self is LinguaLanguageDetectionSettingsCheckFor.OUTPUT_MATCHES_LANGUAGE:
            return output_matches_language()
