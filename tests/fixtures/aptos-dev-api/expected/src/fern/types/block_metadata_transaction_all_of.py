

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address


class BlockMetadataTransactionAllOf(UniversalBaseModel):
    type: str
    id: str = pydantic.Field()
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    round: str = pydantic.Field()
    """
    Unsigned int64 type value
    """

    previous_block_votes: typing.List[Address]
    proposer: str = pydantic.Field()
    """
    Hex-encoded 16 bytes Aptos account address.
    
    Prefixed with `0x` and leading zeros are trimmed.
    
    See [doc](https://diem.github.io/move/address.html) for more details.
    """

    timestamp: str = pydantic.Field()
    """
    Timestamp in microseconds, e.g. ledger / block creation timestamp.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
