

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppInfoLanguage(enum.StrEnum):
    YAML = "yaml"
    PYTHON = "python"

    def visit(self, yaml: typing.Callable[[], T_Result], python: typing.Callable[[], T_Result]) -> T_Result:
        if self is AppInfoLanguage.YAML:
            return yaml()
        if self is AppInfoLanguage.PYTHON:
            return python()
