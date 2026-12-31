

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address
from .big_int_string import BigIntString


class TbdHolder(UniversalBaseModel):
    """
    An allowlisted TBD holder and its balance. Always read with its parent token.
    """

    address: Address
    balance: BigIntString = pydantic.Field()
    """
    TBD balance in whole units (the contract uses decimals = 0)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
