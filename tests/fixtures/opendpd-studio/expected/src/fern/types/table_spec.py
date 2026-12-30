

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .table_spec_function import TableSpecFunction
from .word_format import WordFormat


class TableSpec(UniversalBaseModel):
    """
    A non-linearity as a table: entries at every 2^-frac over [-range, range), values in ``value`` format.
    """

    function: TableSpecFunction
    index_frac: int
    range: float
    value: WordFormat

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
