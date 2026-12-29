

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .extra_snippet_info_response_tidbit_anchor_info import ExtraSnippetInfoResponseTidbitAnchorInfo
from .extra_snippet_info_response_tidbit_type import ExtraSnippetInfoResponseTidbitType


class ExtraSnippetInfoResponseTidbit(UniversalBaseModel):
    anchorinfo: typing.Optional[ExtraSnippetInfoResponseTidbitAnchorInfo] = None
    begin: typing.Optional[int] = pydantic.Field(default=None)
    """
    For tidbits only: position of tidbit in the document. More specifically, tidbit is found at [begin, end) in the document's tokens.
    """

    end: typing.Optional[int] = None
    items: typing.Optional[str] = pydantic.Field(default=None)
    """
    a bitvector of each query term within this tidbit
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    the score for this tidbit if there was one this is returned for Snippets and Tidbits and is only meaningful for comparing between objects of the same type (snippet to snippet, tidbit to tidbit)
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    the tidbit text, with search terms already highlighted
    """

    type: typing.Optional[ExtraSnippetInfoResponseTidbitType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
