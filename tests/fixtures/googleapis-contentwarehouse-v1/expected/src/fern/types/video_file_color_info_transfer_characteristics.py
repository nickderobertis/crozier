

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoFileColorInfoTransferCharacteristics(enum.StrEnum):
    COLOR_TRANSFER_CHARACTERISTICS_BT709 = "COLOR_TRANSFER_CHARACTERISTICS_BT709"
    COLOR_TRANSFER_CHARACTERISTICS_UNSPECIFIED = "COLOR_TRANSFER_CHARACTERISTICS_UNSPECIFIED"
    COLOR_TRANSFER_CHARACTERISTICS_GAMMA22 = "COLOR_TRANSFER_CHARACTERISTICS_GAMMA22"
    COLOR_TRANSFER_CHARACTERISTICS_GAMMA28 = "COLOR_TRANSFER_CHARACTERISTICS_GAMMA28"
    COLOR_TRANSFER_CHARACTERISTICS_SMPTE170M = "COLOR_TRANSFER_CHARACTERISTICS_SMPTE170M"
    COLOR_TRANSFER_CHARACTERISTICS_SMPTE240M = "COLOR_TRANSFER_CHARACTERISTICS_SMPTE240M"
    COLOR_TRANSFER_CHARACTERISTICS_LINEAR = "COLOR_TRANSFER_CHARACTERISTICS_LINEAR"
    COLOR_TRANSFER_CHARACTERISTICS_LOG = "COLOR_TRANSFER_CHARACTERISTICS_LOG"
    COLOR_TRANSFER_CHARACTERISTICS_LOG_SQRT = "COLOR_TRANSFER_CHARACTERISTICS_LOG_SQRT"
    COLOR_TRANSFER_CHARACTERISTICS_IEC6196624 = "COLOR_TRANSFER_CHARACTERISTICS_IEC61966_2_4"
    COLOR_TRANSFER_CHARACTERISTICS_BT1361ECG = "COLOR_TRANSFER_CHARACTERISTICS_BT1361_ECG"
    COLOR_TRANSFER_CHARACTERISTICS_IEC6196621 = "COLOR_TRANSFER_CHARACTERISTICS_IEC61966_2_1"
    COLOR_TRANSFER_CHARACTERISTICS_BT202010 = "COLOR_TRANSFER_CHARACTERISTICS_BT2020_10"
    COLOR_TRANSFER_CHARACTERISTICS_BT202012 = "COLOR_TRANSFER_CHARACTERISTICS_BT2020_12"
    COLOR_TRANSFER_CHARACTERISTICS_SMPTEST2084 = "COLOR_TRANSFER_CHARACTERISTICS_SMPTEST2084"
    COLOR_TRANSFER_CHARACTERISTICS_SMPTEST4281 = "COLOR_TRANSFER_CHARACTERISTICS_SMPTEST428_1"
    COLOR_TRANSFER_CHARACTERISTICS_ARIB_STD_B67 = "COLOR_TRANSFER_CHARACTERISTICS_ARIB_STD_B67"

    def visit(
        self,
        color_transfer_characteristics_bt709: typing.Callable[[], T_Result],
        color_transfer_characteristics_unspecified: typing.Callable[[], T_Result],
        color_transfer_characteristics_gamma22: typing.Callable[[], T_Result],
        color_transfer_characteristics_gamma28: typing.Callable[[], T_Result],
        color_transfer_characteristics_smpte170m: typing.Callable[[], T_Result],
        color_transfer_characteristics_smpte240m: typing.Callable[[], T_Result],
        color_transfer_characteristics_linear: typing.Callable[[], T_Result],
        color_transfer_characteristics_log: typing.Callable[[], T_Result],
        color_transfer_characteristics_log_sqrt: typing.Callable[[], T_Result],
        color_transfer_characteristics_iec6196624: typing.Callable[[], T_Result],
        color_transfer_characteristics_bt1361ecg: typing.Callable[[], T_Result],
        color_transfer_characteristics_iec6196621: typing.Callable[[], T_Result],
        color_transfer_characteristics_bt202010: typing.Callable[[], T_Result],
        color_transfer_characteristics_bt202012: typing.Callable[[], T_Result],
        color_transfer_characteristics_smptest2084: typing.Callable[[], T_Result],
        color_transfer_characteristics_smptest4281: typing.Callable[[], T_Result],
        color_transfer_characteristics_arib_std_b67: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_BT709:
            return color_transfer_characteristics_bt709()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_UNSPECIFIED:
            return color_transfer_characteristics_unspecified()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_GAMMA22:
            return color_transfer_characteristics_gamma22()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_GAMMA28:
            return color_transfer_characteristics_gamma28()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_SMPTE170M:
            return color_transfer_characteristics_smpte170m()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_SMPTE240M:
            return color_transfer_characteristics_smpte240m()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_LINEAR:
            return color_transfer_characteristics_linear()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_LOG:
            return color_transfer_characteristics_log()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_LOG_SQRT:
            return color_transfer_characteristics_log_sqrt()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_IEC6196624:
            return color_transfer_characteristics_iec6196624()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_BT1361ECG:
            return color_transfer_characteristics_bt1361ecg()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_IEC6196621:
            return color_transfer_characteristics_iec6196621()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_BT202010:
            return color_transfer_characteristics_bt202010()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_BT202012:
            return color_transfer_characteristics_bt202012()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_SMPTEST2084:
            return color_transfer_characteristics_smptest2084()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_SMPTEST4281:
            return color_transfer_characteristics_smptest4281()
        if self is VideoFileColorInfoTransferCharacteristics.COLOR_TRANSFER_CHARACTERISTICS_ARIB_STD_B67:
            return color_transfer_characteristics_arib_std_b67()
