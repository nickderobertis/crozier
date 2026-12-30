

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_refcon_mention_spans_segment_item import RepositoryWebrefRefconMentionSpansSegmentItem


class RepositoryWebrefRefconMentionSpans(UniversalBaseModel):
    """
    Describes a mention annotated by Webref in the given document.
    """

    segment: typing.Optional[typing.List[RepositoryWebrefRefconMentionSpansSegmentItem]] = pydantic.Field(default=None)
    """
    Segment types in which the mention appears. Now deprecated, because we only care about CONTENT segments.
    """

    short_token: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="shortToken"),
        pydantic.Field(
            alias="shortToken",
            description="Fingerprinted tokens which form the mention span. We are using 32-bit instead of usual 64bit fingerprints - this greatly reduces the memory footprint while still keeping the chance of collision reasonably low for our specific use case (1 in 4 billion).",
        ),
    ] = None
    """
    Fingerprinted tokens which form the mention span. We are using 32-bit instead of usual 64bit fingerprints - this greatly reduces the memory footprint while still keeping the chance of collision reasonably low for our specific use case (1 in 4 billion).
    """

    token: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Fingerprinted tokens which form the mention span.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
