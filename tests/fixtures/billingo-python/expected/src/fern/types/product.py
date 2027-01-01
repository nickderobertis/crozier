

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .currency import Currency
from .entitlement import Entitlement
from .vat import Vat


class Product(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: str
    comment: typing.Optional[str] = None
    currency: Currency
    vat: Vat
    net_unit_price: typing.Optional[float] = None
    unit: str
    general_ledger_number: typing.Optional[str] = None
    general_ledger_taxcode: typing.Optional[str] = None
    entitlement: typing.Optional[Entitlement] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
