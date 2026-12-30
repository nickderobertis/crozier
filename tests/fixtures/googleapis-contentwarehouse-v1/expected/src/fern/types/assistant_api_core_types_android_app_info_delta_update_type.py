

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesAndroidAppInfoDeltaUpdateType(enum.StrEnum):
    """
    App is installed or deleted.
    """

    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    IS_INSTALLED = "IS_INSTALLED"
    IS_DELETED = "IS_DELETED"

    def visit(
        self,
        unknown_type: typing.Callable[[], T_Result],
        is_installed: typing.Callable[[], T_Result],
        is_deleted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesAndroidAppInfoDeltaUpdateType.UNKNOWN_TYPE:
            return unknown_type()
        if self is AssistantApiCoreTypesAndroidAppInfoDeltaUpdateType.IS_INSTALLED:
            return is_installed()
        if self is AssistantApiCoreTypesAndroidAppInfoDeltaUpdateType.IS_DELETED:
            return is_deleted()
