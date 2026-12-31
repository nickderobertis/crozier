

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DeleteResource(UniversalBaseModel):
    """
    Delete account resource change.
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

    resource: str = pydantic.Field()
    """
    String representation of an on-chain Move struct type.
    
    It is a combination of:
      1. `Move module address`, `module name` and `struct name` joined by `::`.
      2. `struct generic type parameters` joined by `, `.
    
    Examples:
      * `0x1::Aptos::Aptos<0x1::XDX::XDX>`
      * `0x1::Abc::Abc<vector<u8>, vector<u64>>`
      * `0x1::AptosAccount::AccountOperationsCapability`
    
    Note:
      1. Empty chars should be ignored when comparing 2 struct tag ids.
      2. When used in an URL path, should be encoded by url-encoding (AKA percent-encoding).
    
    See [doc](https://diem.github.io/move/structs-and-resources.html) for more details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
