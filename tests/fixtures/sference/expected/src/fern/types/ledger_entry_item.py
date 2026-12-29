

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LedgerEntryItem(UniversalBaseModel):
    id: str
    created_at: dt.datetime
    type: str
    amount_micros: int
    balance_after_micros: typing.Optional[int] = None
    description: str
    external_provider: typing.Optional[str] = None
    external_payment_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
