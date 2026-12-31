

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .entitlement import Entitlement
from .unit_price_type import UnitPriceType
from .vat import Vat


class DocumentProductData(UniversalBaseModel):
    name: str
    unit_price: float
    unit_price_type: UnitPriceType
    quantity: float
    unit: str
    vat: Vat
    comment: typing.Optional[str] = None
    entitlement: typing.Optional[Entitlement] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
