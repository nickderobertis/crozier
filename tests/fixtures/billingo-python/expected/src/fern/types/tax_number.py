

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .check_tax_number_message import CheckTaxNumberMessage


class TaxNumber(UniversalBaseModel):
    tax_number: typing.Optional[str] = None
    result: typing.Optional[CheckTaxNumberMessage] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
