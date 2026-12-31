

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ExportManifestRequestLanguage(enum.StrEnum):
    EN = "en"
    DE = "de"

    def visit(self, en: typing.Callable[[], T_Result], de: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExportManifestRequestLanguage.EN:
            return en()
        if self is ExportManifestRequestLanguage.DE:
            return de()
