

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address
from .bid_index import BidIndex
from .big_int_string import BigIntString
from .bps import Bps
from .hex_string import HexString


class Bid_Sealed(UniversalBaseModel):
    """
    Bid in its sealed or unsealed disclosure state
    """

    state: typing.Literal["sealed"] = "sealed"
    bidder: Address
    bid_index: typing_extensions.Annotated[BidIndex, FieldMetadata(alias="bidIndex"), pydantic.Field(alias="bidIndex")]
    ciphertext: HexString
    plaintext_hash: typing_extensions.Annotated[
        HexString, FieldMetadata(alias="plaintextHash"), pydantic.Field(alias="plaintextHash")
    ]
    md5: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Bid_Unsealed(UniversalBaseModel):
    """
    Bid in its sealed or unsealed disclosure state
    """

    state: typing.Literal["unsealed"] = "unsealed"
    bidder: Address
    bid_index: typing_extensions.Annotated[BidIndex, FieldMetadata(alias="bidIndex"), pydantic.Field(alias="bidIndex")]
    rate: Bps
    units: BigIntString
    md5: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Bid = typing_extensions.Annotated[typing.Union[Bid_Sealed, Bid_Unsealed], pydantic.Field(discriminator="state")]
