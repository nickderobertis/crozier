

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesCloudProviderInfoAgentStyleHeaderTheme(enum.StrEnum):
    DEFAULT = "DEFAULT"
    DARK = "DARK"
    LIGHT = "LIGHT"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        dark: typing.Callable[[], T_Result],
        light: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesCloudProviderInfoAgentStyleHeaderTheme.DEFAULT:
            return default()
        if self is AssistantApiCoreTypesCloudProviderInfoAgentStyleHeaderTheme.DARK:
            return dark()
        if self is AssistantApiCoreTypesCloudProviderInfoAgentStyleHeaderTheme.LIGHT:
            return light()
