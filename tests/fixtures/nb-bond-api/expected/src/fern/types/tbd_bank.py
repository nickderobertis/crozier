

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address


class TbdBank(UniversalBaseModel):
    """
    The commercial bank that owns this TBD token
    """

    name: str = pydantic.Field()
    """
    Owning bank label, e.g. "Nordea Bank"
    """

    address: Address = pydantic.Field()
    """
    Owning bank's EVM address — holds admin / minter / burner on this token
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
