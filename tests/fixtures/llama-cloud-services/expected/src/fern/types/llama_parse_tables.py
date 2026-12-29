

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParseTables(UniversalBaseModel):
    compact_markdown_tables: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Use compact formatting for markdown tables
    """

    output_tables_as_markdown: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Output tables in markdown format
    """

    markdown_table_multiline_separator: typing.Optional[str] = pydantic.Field(default=None)
    """
    Separator for multiline content in markdown tables
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
