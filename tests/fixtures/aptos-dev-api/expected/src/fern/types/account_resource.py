

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AccountResource(UniversalBaseModel):
    """
    Account resource is a Move struct value belongs to an account.
    """

    type: str = pydantic.Field()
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

    data: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Account resource data is JSON representation of the Move struct `type`.
    
    Move struct field name and value are serialized as object property name and value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
