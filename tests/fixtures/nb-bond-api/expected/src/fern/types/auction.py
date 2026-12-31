

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address
from .allocation import Allocation
from .auction_contracts import AuctionContracts
from .auction_id import AuctionId
from .auction_status import AuctionStatus
from .auction_txs import AuctionTxs
from .auction_type import AuctionType
from .bid import Bid
from .big_int_string import BigIntString
from .hex_string import HexString
from .isin import Isin


class Auction(UniversalBaseModel):
    """
    Auction subtree. Bid shape is discriminated by state; allocation is null until close.
    """

    id: AuctionId
    isin: Isin
    type: AuctionType
    status: AuctionStatus
    end: typing.Optional[BigIntString] = None
    size: typing.Optional[BigIntString] = None
    maturity_duration: typing_extensions.Annotated[
        typing.Optional[BigIntString], FieldMetadata(alias="maturityDuration"), pydantic.Field(alias="maturityDuration")
    ] = None
    owner: Address
    sealing_pub_key: typing_extensions.Annotated[
        HexString, FieldMetadata(alias="sealingPubKey"), pydantic.Field(alias="sealingPubKey")
    ]
    contracts: AuctionContracts
    bids: typing.List[Bid]
    allocation: typing.Optional[Allocation] = None
    txs: AuctionTxs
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
