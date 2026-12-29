

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Language(enum.StrEnum):
    """
    Programming language of the `code`.
    """

    LANGUAGE_UNSPECIFIED = "LANGUAGE_UNSPECIFIED"
    PYTHON = "PYTHON"

    def visit(
        self, language_unspecified: typing.Callable[[], T_Result], python: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is Language.LANGUAGE_UNSPECIFIED:
            return language_unspecified()
        if self is Language.PYTHON:
            return python()
