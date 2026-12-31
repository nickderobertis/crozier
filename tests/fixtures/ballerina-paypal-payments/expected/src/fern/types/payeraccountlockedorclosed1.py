

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payeraccountlockedorclosed1description import Payeraccountlockedorclosed1Description


class Payeraccountlockedorclosed1(UniversalBaseModel):
    description: typing.Optional[Payeraccountlockedorclosed1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
