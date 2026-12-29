

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_parse_pages import LlamaParsePages
from .llama_parse_tables import LlamaParseTables


class LlamaParseMarkdownOptions(UniversalBaseModel):
    annotate_links: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Add annotations to links in markdown output
    """

    pages: typing.Optional[LlamaParsePages] = pydantic.Field(default=None)
    """
    Page formatting options for markdown
    """

    tables: typing.Optional[LlamaParseTables] = pydantic.Field(default=None)
    """
    Table formatting options for markdown
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
