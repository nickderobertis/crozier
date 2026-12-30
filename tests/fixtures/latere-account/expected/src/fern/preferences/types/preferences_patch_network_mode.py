

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PreferencesPatchNetworkMode(enum.StrEnum):
    LISTED = "listed"
    PACKAGE_MANAGERS = "package_managers"
    ASK = "ask"
    OPEN = "open"

    def visit(
        self,
        listed: typing.Callable[[], T_Result],
        package_managers: typing.Callable[[], T_Result],
        ask: typing.Callable[[], T_Result],
        open: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PreferencesPatchNetworkMode.LISTED:
            return listed()
        if self is PreferencesPatchNetworkMode.PACKAGE_MANAGERS:
            return package_managers()
        if self is PreferencesPatchNetworkMode.ASK:
            return ask()
        if self is PreferencesPatchNetworkMode.OPEN:
            return open()
