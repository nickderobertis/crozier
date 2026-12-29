

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .table_summary_out import TableSummaryOut


class TableListOut(UniversalBaseModel):
    """
    Every table in one category, plus the subcategories present in it.

    `subcategories` is derived from the tables actually returned, not the
    global registry — a category-scoped dropdown should never offer a
    subcategory that has zero tables under this category.
    """

    category: str
    subcategories: typing.List[str]
    tables: typing.List[TableSummaryOut]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
