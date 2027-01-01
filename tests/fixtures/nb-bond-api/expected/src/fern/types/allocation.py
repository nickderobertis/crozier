

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .allocation_entry import AllocationEntry
from .auction_type import AuctionType
from .big_int_string import BigIntString
from .bps import Bps
from .hex_string import HexString


class Allocation(UniversalBaseModel):
    """
    Computed allocation result for a closed auction
    """

    clearing_rate: typing_extensions.Annotated[
        Bps, FieldMetadata(alias="clearingRate"), pydantic.Field(alias="clearingRate")
    ]
    total_allocated: typing_extensions.Annotated[
        BigIntString, FieldMetadata(alias="totalAllocated"), pydantic.Field(alias="totalAllocated")
    ]
    hash: HexString = pydantic.Field()
    """
    Off-chain commitment to the computed allocation (clearing rate + each bidder share); recomputed server-side and confirmed by the operator at finalisation.
    """

    auction_type: typing_extensions.Annotated[
        AuctionType, FieldMetadata(alias="auctionType"), pydantic.Field(alias="auctionType")
    ]
    computed_at: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="computedAt"),
        pydantic.Field(alias="computedAt", description="Unix timestamp in milliseconds."),
    ]
    """
    Unix timestamp in milliseconds.
    """

    entries: typing.List[AllocationEntry]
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
