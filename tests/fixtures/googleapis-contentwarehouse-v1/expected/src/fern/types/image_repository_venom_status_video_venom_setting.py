

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryVenomStatusVideoVenomSetting(enum.StrEnum):
    """
    This field is not persisted anywhere. It is only used in deletion service for converying the VideoVenomSetting when deleting Venom data.
    """

    VIDEO_VENOM_SETTING_COMMON = "VIDEO_VENOM_SETTING_COMMON"
    VIDEO_VENOM_SETTING_VINEYARD = "VIDEO_VENOM_SETTING_VINEYARD"

    def visit(
        self,
        video_venom_setting_common: typing.Callable[[], T_Result],
        video_venom_setting_vineyard: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryVenomStatusVideoVenomSetting.VIDEO_VENOM_SETTING_COMMON:
            return video_venom_setting_common()
        if self is ImageRepositoryVenomStatusVideoVenomSetting.VIDEO_VENOM_SETTING_VINEYARD:
            return video_venom_setting_vineyard()
