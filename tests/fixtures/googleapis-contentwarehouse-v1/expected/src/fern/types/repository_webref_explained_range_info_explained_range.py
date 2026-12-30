

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_segment_mention import RepositoryWebrefSegmentMention


class RepositoryWebrefExplainedRangeInfoExplainedRange(UniversalBaseModel):
    """
    A range of the annotated document explained by an entity.
    """

    mention: typing.Optional[RepositoryWebrefSegmentMention] = pydantic.Field(default=None)
    """
    SegmentMention describing the occurrence of the token in the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
