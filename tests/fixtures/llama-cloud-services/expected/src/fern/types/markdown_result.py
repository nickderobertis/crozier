

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .markdown_result_pages_item import MarkdownResultPagesItem


class MarkdownResult(UniversalBaseModel):
    pages: typing.List[MarkdownResultPagesItem] = pydantic.Field()
    """
    List of markdown pages or failed page entries
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
