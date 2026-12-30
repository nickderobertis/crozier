

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MajelContactInformationShortcutInformationShortcutContactType(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    NON_SHORTCUT = "NON_SHORTCUT"
    INDIVIDUAL = "INDIVIDUAL"
    GROUP = "GROUP"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        non_shortcut: typing.Callable[[], T_Result],
        individual: typing.Callable[[], T_Result],
        group: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MajelContactInformationShortcutInformationShortcutContactType.UNSPECIFIED:
            return unspecified()
        if self is MajelContactInformationShortcutInformationShortcutContactType.NON_SHORTCUT:
            return non_shortcut()
        if self is MajelContactInformationShortcutInformationShortcutContactType.INDIVIDUAL:
            return individual()
        if self is MajelContactInformationShortcutInformationShortcutContactType.GROUP:
            return group()
