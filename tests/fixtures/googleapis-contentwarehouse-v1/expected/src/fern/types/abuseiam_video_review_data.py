

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .abuseiam_video_reviewer import AbuseiamVideoReviewer


class AbuseiamVideoReviewData(UniversalBaseModel):
    """
    Information about a video review.
    """

    reference_fragment: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="referenceFragment"),
        pydantic.Field(
            alias="referenceFragment", description="Serialized repeated youtube_admin.adminmatch.csai.ReferenceFragment"
        ),
    ] = None
    """
    Serialized repeated youtube_admin.adminmatch.csai.ReferenceFragment
    """

    reviewer: typing.Optional[AbuseiamVideoReviewer] = pydantic.Field(default=None)
    """
    Information about the video reviewer.
    """

    video_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoId"),
        pydantic.Field(alias="videoId", description="The Viper id of the video."),
    ] = None
    """
    The Viper id of the video.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
