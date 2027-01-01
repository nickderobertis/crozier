

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettingsStorageAssetTransform(enum.StrEnum):
    """
    What transformations are allowed in the assets endpoint.
    """

    ALL = "all"
    NONE = "none"
    PRESETS = "presets"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        presets: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SettingsStorageAssetTransform.ALL:
            return all_()
        if self is SettingsStorageAssetTransform.NONE:
            return none()
        if self is SettingsStorageAssetTransform.PRESETS:
            return presets()
