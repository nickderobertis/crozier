

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .auction import Auction
from .big_int_string import BigIntString
from .bond_contracts import BondContracts
from .bond_coupon import BondCoupon
from .bond_maturity import BondMaturity
from .bond_status import BondStatus
from .holder_balance import HolderBalance
from .isin import Isin


class Bond(UniversalBaseModel):
    """
    Bond resource carrying the full subtree of auctions, bids, allocations, and holders.
    """

    isin: Isin
    status: BondStatus
    disabled: bool
    total_supply: typing_extensions.Annotated[
        typing.Optional[BigIntString], FieldMetadata(alias="totalSupply"), pydantic.Field(alias="totalSupply")
    ] = None
    contracts: BondContracts
    maturity: typing.Optional[BondMaturity] = None
    coupon: typing.Optional[BondCoupon] = None
    holders: typing.List[HolderBalance]
    auctions: typing.List[Auction]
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
