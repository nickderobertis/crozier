

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParsePages(UniversalBaseModel):
    merge_tables_across_pages_in_markdown: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Merge tables that span across pages in markdown output
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
