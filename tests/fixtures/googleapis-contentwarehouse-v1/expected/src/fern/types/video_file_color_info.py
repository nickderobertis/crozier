

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_file_color_info_matrix_coefficients import VideoFileColorInfoMatrixCoefficients
from .video_file_color_info_primaries import VideoFileColorInfoPrimaries
from .video_file_color_info_range import VideoFileColorInfoRange
from .video_file_color_info_transfer_characteristics import VideoFileColorInfoTransferCharacteristics


class VideoFileColorInfo(UniversalBaseModel):
    """
    A message holding all of the color information about a signal: -Color primaries identify the meaning of red, green, and blue ( and the white point). -The transfer characteristic identifies the mapping used to go between linear and coded values of light. -The matrix coefficients identifies, e.g., the conversion between Ycbcr to RGB (in the space of the primaries) -And the color range defines the min/max of the levels used.
    """

    matrix_coefficients: typing_extensions.Annotated[
        typing.Optional[VideoFileColorInfoMatrixCoefficients],
        FieldMetadata(alias="matrixCoefficients"),
        pydantic.Field(alias="matrixCoefficients"),
    ] = None
    primaries: typing.Optional[VideoFileColorInfoPrimaries] = None
    range: typing.Optional[VideoFileColorInfoRange] = None
    transfer_characteristics: typing_extensions.Annotated[
        typing.Optional[VideoFileColorInfoTransferCharacteristics],
        FieldMetadata(alias="transferCharacteristics"),
        pydantic.Field(alias="transferCharacteristics"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
