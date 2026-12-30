

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_mention import RepositoryWebrefMention
from .repository_webref_segment_mention_segment_type import RepositoryWebrefSegmentMentionSegmentType


class RepositoryWebrefSegmentMention(UniversalBaseModel):
    """
    A single Mention within a segment as defined by SegmentMentions.SegmentType
    """

    mention: typing.Optional[RepositoryWebrefMention] = None
    segment_type: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefSegmentMentionSegmentType],
        FieldMetadata(alias="segmentType"),
        pydantic.Field(alias="segmentType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
