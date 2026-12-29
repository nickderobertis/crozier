

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ranked_bank_out import RankedBankOut


class TableOverviewOut(UniversalBaseModel):
    """
    One table, as the overview agent read it.
    """

    table_id: str
    locale: str
    summary: str
    recommended: typing.Optional[typing.List[RankedBankOut]] = pydantic.Field(default=None)
    """
    At most two, best first. Empty when the page supports no pick.
    """

    not_recommended: typing.Optional[typing.List[RankedBankOut]] = pydantic.Field(default=None)
    """
    At most two: weakest terms, or banks that do not offer this.
    """

    caveat: typing.Optional[str] = None
    generated_at: dt.datetime
    model: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
