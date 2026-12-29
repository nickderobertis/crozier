

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rate_fee_detail_response import RateFeeDetailResponse


class RateFeeResponse(UniversalBaseModel):
    """
    An object describing the fees added on top of the rate provided via the `price` attribute.
    """

    total: str = pydantic.Field()
    """
    The total fee to be applied.
    """

    asset: str = pydantic.Field()
    """
    The asset the fee will be charged in. Must be represented in [Asset Identification Format](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0038.md#asset-identification-format).
    """

    details: typing.Optional[typing.List[RateFeeDetailResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
