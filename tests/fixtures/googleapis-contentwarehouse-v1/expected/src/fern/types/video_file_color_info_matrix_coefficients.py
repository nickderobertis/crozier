

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoFileColorInfoMatrixCoefficients(enum.StrEnum):
    COLOR_MATRIX_COEFFICIENTS_RGB = "COLOR_MATRIX_COEFFICIENTS_RGB"
    COLOR_MATRIX_COEFFICIENTS_BT709 = "COLOR_MATRIX_COEFFICIENTS_BT709"
    COLOR_MATRIX_COEFFICIENTS_UNSPECIFIED = "COLOR_MATRIX_COEFFICIENTS_UNSPECIFIED"
    COLOR_MATRIX_COEFFICIENTS_FCC = "COLOR_MATRIX_COEFFICIENTS_FCC"
    COLOR_MATRIX_COEFFICIENTS_BT470BG = "COLOR_MATRIX_COEFFICIENTS_BT470BG"
    COLOR_MATRIX_COEFFICIENTS_SMPTE170M = "COLOR_MATRIX_COEFFICIENTS_SMPTE170M"
    COLOR_MATRIX_COEFFICIENTS_SMPTE240M = "COLOR_MATRIX_COEFFICIENTS_SMPTE240M"
    COLOR_MATRIX_COEFFICIENTS_YCOCG = "COLOR_MATRIX_COEFFICIENTS_YCOCG"
    COLOR_MATRIX_COEFFICIENTS_BT2020NCL = "COLOR_MATRIX_COEFFICIENTS_BT2020_NCL"
    COLOR_MATRIX_COEFFICIENTS_BT2020CL = "COLOR_MATRIX_COEFFICIENTS_BT2020_CL"
    COLOR_MATRIX_COEFFICIENTS_SMPTE2085 = "COLOR_MATRIX_COEFFICIENTS_SMPTE2085"
    COLOR_MATRIX_COEFFICIENTS_CHROMA_DERIVED_NCL = "COLOR_MATRIX_COEFFICIENTS_CHROMA_DERIVED_NCL"
    COLOR_MATRIX_COEFFICIENTS_CHROMA_DERIVED_CL = "COLOR_MATRIX_COEFFICIENTS_CHROMA_DERIVED_CL"
    COLOR_MATRIX_COEFFICIENTS_ICTCP = "COLOR_MATRIX_COEFFICIENTS_ICTCP"

    def visit(
        self,
        color_matrix_coefficients_rgb: typing.Callable[[], T_Result],
        color_matrix_coefficients_bt709: typing.Callable[[], T_Result],
        color_matrix_coefficients_unspecified: typing.Callable[[], T_Result],
        color_matrix_coefficients_fcc: typing.Callable[[], T_Result],
        color_matrix_coefficients_bt470bg: typing.Callable[[], T_Result],
        color_matrix_coefficients_smpte170m: typing.Callable[[], T_Result],
        color_matrix_coefficients_smpte240m: typing.Callable[[], T_Result],
        color_matrix_coefficients_ycocg: typing.Callable[[], T_Result],
        color_matrix_coefficients_bt2020ncl: typing.Callable[[], T_Result],
        color_matrix_coefficients_bt2020cl: typing.Callable[[], T_Result],
        color_matrix_coefficients_smpte2085: typing.Callable[[], T_Result],
        color_matrix_coefficients_chroma_derived_ncl: typing.Callable[[], T_Result],
        color_matrix_coefficients_chroma_derived_cl: typing.Callable[[], T_Result],
        color_matrix_coefficients_ictcp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_RGB:
            return color_matrix_coefficients_rgb()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_BT709:
            return color_matrix_coefficients_bt709()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_UNSPECIFIED:
            return color_matrix_coefficients_unspecified()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_FCC:
            return color_matrix_coefficients_fcc()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_BT470BG:
            return color_matrix_coefficients_bt470bg()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_SMPTE170M:
            return color_matrix_coefficients_smpte170m()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_SMPTE240M:
            return color_matrix_coefficients_smpte240m()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_YCOCG:
            return color_matrix_coefficients_ycocg()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_BT2020NCL:
            return color_matrix_coefficients_bt2020ncl()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_BT2020CL:
            return color_matrix_coefficients_bt2020cl()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_SMPTE2085:
            return color_matrix_coefficients_smpte2085()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_CHROMA_DERIVED_NCL:
            return color_matrix_coefficients_chroma_derived_ncl()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_CHROMA_DERIVED_CL:
            return color_matrix_coefficients_chroma_derived_cl()
        if self is VideoFileColorInfoMatrixCoefficients.COLOR_MATRIX_COEFFICIENTS_ICTCP:
            return color_matrix_coefficients_ictcp()
