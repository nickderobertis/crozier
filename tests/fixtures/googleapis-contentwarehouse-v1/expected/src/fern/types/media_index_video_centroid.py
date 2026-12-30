

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_index_video_centroid_domain_score import MediaIndexVideoCentroidDomainScore


class MediaIndexVideoCentroid(UniversalBaseModel):
    """
    Data about the behavior of the video across the pages it is embedded in.
    """

    domain_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[MediaIndexVideoCentroidDomainScore]],
        FieldMetadata(alias="domainScores"),
        pydantic.Field(alias="domainScores"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
