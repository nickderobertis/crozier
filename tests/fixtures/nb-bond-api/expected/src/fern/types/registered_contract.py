

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address


class RegisteredContract(UniversalBaseModel):
    """
    A contract registered in the GlobalRegistry (name -> address)
    """

    name: str = pydantic.Field()
    """
    Name the contract is registered under in GlobalRegistry
    """

    address: Address

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
