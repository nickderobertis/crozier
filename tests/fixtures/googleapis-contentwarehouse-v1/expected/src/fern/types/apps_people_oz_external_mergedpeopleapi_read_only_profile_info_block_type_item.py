

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoBlockTypeItem(enum.StrEnum):
    BLOCK_TYPE_UNKNOWN = "BLOCK_TYPE_UNKNOWN"
    CIRCLE = "CIRCLE"
    LEGACY = "LEGACY"

    def visit(
        self,
        block_type_unknown: typing.Callable[[], T_Result],
        circle: typing.Callable[[], T_Result],
        legacy: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoBlockTypeItem.BLOCK_TYPE_UNKNOWN:
            return block_type_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoBlockTypeItem.CIRCLE:
            return circle()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoBlockTypeItem.LEGACY:
            return legacy()
