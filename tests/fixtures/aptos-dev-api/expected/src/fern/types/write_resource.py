

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .account_resource import AccountResource


class WriteResource(UniversalBaseModel):
    """
    Write account resource
    """

    state_key_hash: str = pydantic.Field()
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    address: str = pydantic.Field()
    """
    Hex-encoded 16 bytes Aptos account address.
    
    Prefixed with `0x` and leading zeros are trimmed.
    
    See [doc](https://diem.github.io/move/address.html) for more details.
    """

    data: AccountResource

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
