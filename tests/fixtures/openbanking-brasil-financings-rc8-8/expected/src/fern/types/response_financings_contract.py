

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .financings_contract import FinancingsContract
from .links import Links
from .meta import Meta


class ResponseFinancingsContract(UniversalBaseModel):
    data: FinancingsContract
    links: Links
    meta: Meta

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
