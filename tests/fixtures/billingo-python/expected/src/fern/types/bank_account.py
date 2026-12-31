

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .currency import Currency


class BankAccount(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: str
    account_number: str
    account_number_iban: typing.Optional[str] = None
    swift: typing.Optional[str] = None
    currency: Currency
    need_qr: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
