

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TableItemWrite(UniversalBaseModel):
    handle: str = pydantic.Field()
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    key: str = pydantic.Field()
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    value: str = pydantic.Field()
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
