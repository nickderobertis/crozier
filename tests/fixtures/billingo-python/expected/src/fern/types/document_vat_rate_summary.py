

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DocumentVatRateSummary(UniversalBaseModel):
    vat_name: typing.Optional[str] = None
    vat_percentage: typing.Optional[float] = None
    vat_rate_net_amount: typing.Optional[float] = None
    vat_rate_vat_amount: typing.Optional[float] = None
    vat_rate_vat_amount_local: typing.Optional[float] = None
    vat_rate_gross_amount: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
