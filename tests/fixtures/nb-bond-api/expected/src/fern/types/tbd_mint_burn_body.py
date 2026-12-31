

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address
from .big_int_string import BigIntString


class TbdMintBurnBody(UniversalBaseModel):
    """
    Body for TBD mint / burn operations
    """

    address: Address = pydantic.Field()
    """
    Target address (must be on the TBD allowlist)
    """

    amount: BigIntString = pydantic.Field()
    """
    Amount in whole TBD units (decimals = 0)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
