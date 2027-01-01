

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address
from .bid_index import BidIndex
from .hex_string import HexString
from .sealed_bid_state import SealedBidState


class SealedBid(UniversalBaseModel):
    """
    Encrypted bid visible before auction close
    """

    bidder: Address
    state: SealedBidState
    bid_index: typing_extensions.Annotated[BidIndex, FieldMetadata(alias="bidIndex"), pydantic.Field(alias="bidIndex")]
    ciphertext: HexString
    plaintext_hash: typing_extensions.Annotated[
        HexString, FieldMetadata(alias="plaintextHash"), pydantic.Field(alias="plaintextHash")
    ]
    md5: str = pydantic.Field()
    """
    MD5 of canonical (key-sorted) JSON of this DTO. Server-computed; clients compare as opaque strings for cache validation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
