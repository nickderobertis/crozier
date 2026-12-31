

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DeleteModule(UniversalBaseModel):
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

    module: str = pydantic.Field()
    """
    Move module id is a string representation of Move module.
    
    Format: "{address}::{module name}"
    
    `address` should be hex-encoded 16 bytes account address
    that is prefixed with `0x` and leading zeros are trimmed.
    
    Module name is case-sensitive.
    
    See [doc](https://diem.github.io/move/modules-and-scripts.html#modules) for more details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
