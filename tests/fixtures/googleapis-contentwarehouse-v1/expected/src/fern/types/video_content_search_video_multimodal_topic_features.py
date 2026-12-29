

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_frame_starburst_data import VideoContentSearchFrameStarburstData


class VideoContentSearchVideoMultimodalTopicFeatures(UniversalBaseModel):
    """
    Video-level Multimodal features for generated topics. Next ID: 2
    """

    frame_starburst_data: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchFrameStarburstData]],
        FieldMetadata(alias="frameStarburstData"),
        pydantic.Field(alias="frameStarburstData", description="Starburst vectors. Sorted by timestamp."),
    ] = None
    """
    Starburst vectors. Sorted by timestamp.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
