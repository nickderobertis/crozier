

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_range_annotations_type import RepositoryWebrefRangeAnnotationsType
from .repository_webref_segment_mentions import RepositoryWebrefSegmentMentions


class RepositoryWebrefRangeAnnotations(UniversalBaseModel):
    """
    The fields hold "non-entity" annotations of text.
    """

    segment_mentions: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefSegmentMentions]],
        FieldMetadata(alias="segmentMentions"),
        pydantic.Field(
            alias="segmentMentions",
            description="The actual mentions. Note SegmentMentions contains some fields specific to entity annotation, and those are typically not populated here.",
        ),
    ] = None
    """
    The actual mentions. Note SegmentMentions contains some fields specific to entity annotation, and those are typically not populated here.
    """

    type: typing.Optional[RepositoryWebrefRangeAnnotationsType] = pydantic.Field(default=None)
    """
    The type of ranges contained in this message.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
