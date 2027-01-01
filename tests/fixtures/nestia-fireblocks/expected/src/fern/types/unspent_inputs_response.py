

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .unspent_input import UnspentInput


class UnspentInputsResponse(UniversalBaseModel):
    input: typing.Optional[UnspentInput] = None
    address: typing.Optional[str] = None
    amount: typing.Optional[str] = None
    confirmations: typing.Optional[float] = None
    status: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
