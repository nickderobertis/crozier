

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .decimals import Decimals
from .export_column_in_align import ExportColumnInAlign


class ExportColumnIn(UniversalBaseModel):
    key: str
    label: typing.Optional[str] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The contract's column type. Unknown values are treated as text.
    """

    align: typing.Optional[ExportColumnInAlign] = None
    currency: typing.Optional[str] = pydantic.Field(default=None)
    """
    ISO code, for `money` columns.
    """

    decimals: typing.Optional[Decimals] = pydantic.Field(default=None)
    """
    Decimal places for a `number` column. Sent because Excel needs a number format, and an FX rate rounded to whole lira erases the very comparison the column exists for.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
