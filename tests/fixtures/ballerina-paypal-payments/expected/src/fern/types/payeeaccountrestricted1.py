

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payeeaccountrestricted1description import Payeeaccountrestricted1Description


class Payeeaccountrestricted1(UniversalBaseModel):
    description: typing.Optional[Payeeaccountrestricted1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
