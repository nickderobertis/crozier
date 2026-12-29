

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoFileContentLightLevel(UniversalBaseModel):
    """
    A message holding the equivalent of the content light level information in HEVC or its representation in matroska/webm. This gives coarse stats on the luminance levels in the content and may be used as a hint by algorithms & displays to tone map.
    """

    max_content_light_level: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxContentLightLevel"),
        pydantic.Field(
            alias="maxContentLightLevel",
            description="Defines the maximum content light level (in cd/m^2) over the entire video.",
        ),
    ] = None
    """
    Defines the maximum content light level (in cd/m^2) over the entire video.
    """

    max_frame_average_light_level: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxFrameAverageLightLevel"),
        pydantic.Field(
            alias="maxFrameAverageLightLevel",
            description="The maximum (over entire video) of the frame average light level.",
        ),
    ] = None
    """
    The maximum (over entire video) of the frame average light level.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
