

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_snippets_truncation_snippet_bolded_range_position import (
    QualitySnippetsTruncationSnippetBoldedRangePosition,
)
from .quality_snippets_truncation_snippet_bolded_range_type import QualitySnippetsTruncationSnippetBoldedRangeType


class QualitySnippetsTruncationSnippetBoldedRange(UniversalBaseModel):
    """
    A bolded range in printed snippet lines.
    """

    begin: typing.Optional[QualitySnippetsTruncationSnippetBoldedRangePosition] = pydantic.Field(default=None)
    """
    Bolded range [begin, end)
    """

    end: typing.Optional[QualitySnippetsTruncationSnippetBoldedRangePosition] = None
    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Only populated for debugging.
    """

    type: typing.Optional[QualitySnippetsTruncationSnippetBoldedRangeType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
