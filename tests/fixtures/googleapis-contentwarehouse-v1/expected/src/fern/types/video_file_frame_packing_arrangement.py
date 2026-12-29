

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_file_frame_packing_arrangement_interpretation import VideoFileFramePackingArrangementInterpretation
from .video_file_frame_packing_arrangement_type import VideoFileFramePackingArrangementType


class VideoFileFramePackingArrangement(UniversalBaseModel):
    """
    Information on Frame Packing arrangement
    """

    grid_offset0horizontal: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="gridOffset0Horizontal"),
        pydantic.Field(alias="gridOffset0Horizontal", description="Grid positions"),
    ] = None
    """
    Grid positions
    """

    grid_offset0vertical: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="gridOffset0Vertical"), pydantic.Field(alias="gridOffset0Vertical")
    ] = None
    grid_offset1horizontal: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="gridOffset1Horizontal"),
        pydantic.Field(alias="gridOffset1Horizontal"),
    ] = None
    grid_offset1vertical: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="gridOffset1Vertical"), pydantic.Field(alias="gridOffset1Vertical")
    ] = None
    interpretation: typing.Optional[VideoFileFramePackingArrangementInterpretation] = pydantic.Field(default=None)
    """
    Content interpretation
    """

    quincunx_sampling: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="quincunxSampling"),
        pydantic.Field(
            alias="quincunxSampling", description="Quincunx sampling flag indicating if quincunx sampling is used"
        ),
    ] = None
    """
    Quincunx sampling flag indicating if quincunx sampling is used
    """

    type: typing.Optional[VideoFileFramePackingArrangementType] = pydantic.Field(default=None)
    """
    Arrangement type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
