

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .write_set_change import WriteSetChange


class OnChainTransactionInfo(UniversalBaseModel):
    version: str = pydantic.Field()
    """
    Unsigned int64 type value
    """

    hash: str = pydantic.Field()
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    state_root_hash: str = pydantic.Field()
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    event_root_hash: str = pydantic.Field()
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    gas_used: str = pydantic.Field()
    """
    Unsigned int64 type value
    """

    success: bool = pydantic.Field()
    """
    Transaction execution result (success: true, failure: false).
    See `vm_status` for human readable error message from Aptos VM.
    """

    vm_status: str = pydantic.Field()
    """
    Human readable transaction execution result message from Aptos VM.
    """

    accumulator_root_hash: str = pydantic.Field()
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    changes: typing.List[WriteSetChange]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
