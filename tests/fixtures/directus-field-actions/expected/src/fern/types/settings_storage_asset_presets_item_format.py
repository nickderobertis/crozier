

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettingsStorageAssetPresetsItemFormat(enum.StrEnum):
    """
    Reformat output image
    """

    EMPTY = ""
    JPEG = "jpeg"
    PNG = "png"
    WEBP = "webp"
    TIFF = "tiff"
    AVIF = "avif"

    def visit(
        self,
        empty: typing.Callable[[], T_Result],
        jpeg: typing.Callable[[], T_Result],
        png: typing.Callable[[], T_Result],
        webp: typing.Callable[[], T_Result],
        tiff: typing.Callable[[], T_Result],
        avif: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SettingsStorageAssetPresetsItemFormat.EMPTY:
            return empty()
        if self is SettingsStorageAssetPresetsItemFormat.JPEG:
            return jpeg()
        if self is SettingsStorageAssetPresetsItemFormat.PNG:
            return png()
        if self is SettingsStorageAssetPresetsItemFormat.WEBP:
            return webp()
        if self is SettingsStorageAssetPresetsItemFormat.TIFF:
            return tiff()
        if self is SettingsStorageAssetPresetsItemFormat.AVIF:
            return avif()
