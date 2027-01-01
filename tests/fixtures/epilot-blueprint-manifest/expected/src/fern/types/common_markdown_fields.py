

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .common_markdown_fields_markdown import CommonMarkdownFieldsMarkdown


class CommonMarkdownFields(UniversalBaseModel):
    markdown: typing.Optional[CommonMarkdownFieldsMarkdown] = pydantic.Field(default=None)
    """
    Markdown content part of a manifest file
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
