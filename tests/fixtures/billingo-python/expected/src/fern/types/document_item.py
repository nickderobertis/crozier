

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .entitlement import Entitlement
from .vat import Vat


class DocumentItem(UniversalBaseModel):
    product_id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    net_unit_amount: typing.Optional[float] = None
    quantity: typing.Optional[float] = None
    unit: typing.Optional[str] = None
    net_amount: typing.Optional[float] = None
    gross_amount: typing.Optional[float] = None
    vat: typing.Optional[Vat] = None
    vat_amount: typing.Optional[float] = None
    entitlement: typing.Optional[Entitlement] = None
    comment: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
