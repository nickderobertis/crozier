

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_youtube_processing_filter_previews_filtered_reason_item import (
    ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem,
)


class ImageRepositoryYoutubeProcessingFilter(UniversalBaseModel):
    """
    Next available tag: 13
    """

    previews_filtered_reason: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem]],
        FieldMetadata(alias="previewsFilteredReason"),
        pydantic.Field(alias="previewsFilteredReason"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
