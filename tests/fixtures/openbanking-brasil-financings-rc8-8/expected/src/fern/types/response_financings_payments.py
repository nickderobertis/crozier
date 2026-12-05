

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .financings_payments import FinancingsPayments
from .links import Links
from .meta import Meta


class ResponseFinancingsPayments(UniversalBaseModel):
    data: FinancingsPayments
    links: Links
    meta: Meta

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
