

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_mention import RepositoryWebrefMention
from .repository_webref_segment_mentions_segment_type import RepositoryWebrefSegmentMentionsSegmentType


class RepositoryWebrefSegmentMentions(UniversalBaseModel):
    """
    Annotations of a single docjoin segment. A CDoc has several distinct data types which we call "segments" (see SegmentType for complete list). SegmentMentions contains all the mentions for a given (document, segment) pair. For queries there is only a single CONTENT segment.
    """

    mention: typing.Optional[typing.List[RepositoryWebrefMention]] = pydantic.Field(default=None)
    """
    A list of all the places the entity in question was annotated within this segment. The (indexing.annotations.goldmine) option is for Goldmine AnnotationsFinder to include Mention only when segment_type="CONTENT"
    """

    segment_type: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefSegmentMentionsSegmentType],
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
