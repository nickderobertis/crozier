

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address
from .big_int_string import BigIntString
from .bps import Bps


class AllocationEntry(UniversalBaseModel):
    """
    A single bidder share of a completed allocation
    """

    bidder: Address
    units: BigIntString
    rate: Bps

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
