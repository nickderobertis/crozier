

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettingsStorageAssetPresetsItemFit(enum.StrEnum):
    """
    Whether to crop the thumbnail to match the size, or maintain the aspect ratio.
    """

    COVER = "cover"
    CONTAIN = "contain"
    INSIDE = "inside"
    OUTSIDE = "outside"

    def visit(
        self,
        cover: typing.Callable[[], T_Result],
        contain: typing.Callable[[], T_Result],
        inside: typing.Callable[[], T_Result],
        outside: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SettingsStorageAssetPresetsItemFit.COVER:
            return cover()
        if self is SettingsStorageAssetPresetsItemFit.CONTAIN:
            return contain()
        if self is SettingsStorageAssetPresetsItemFit.INSIDE:
            return inside()
        if self is SettingsStorageAssetPresetsItemFit.OUTSIDE:
            return outside()
