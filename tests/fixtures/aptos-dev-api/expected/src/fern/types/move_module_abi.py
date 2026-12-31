

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .move_function import MoveFunction
from .move_module_id import MoveModuleId
from .move_struct import MoveStruct


class MoveModuleAbi(UniversalBaseModel):
    """
    Move Module ABI is JSON representation of Move module binary interface.
    """

    address: str = pydantic.Field()
    """
    Hex-encoded 16 bytes Aptos account address.
    
    Prefixed with `0x` and leading zeros are trimmed.
    
    See [doc](https://diem.github.io/move/address.html) for more details.
    """

    name: str
    friends: typing.List[MoveModuleId]
    exposed_functions: typing.List[MoveFunction]
    structs: typing.List[MoveStruct]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
