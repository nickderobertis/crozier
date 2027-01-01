

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OfferPayloadPriceSchedule(UniversalBaseModel):
    base_fee_msat: typing.Optional[int] = pydantic.Field(default=None)
    """
    Fixed fee in millisatoshis regardless of outcome.
    """

    success_fee_msat: typing.Optional[int] = pydantic.Field(default=None)
    """
    Fee in millisatoshis charged only on successful execution.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
