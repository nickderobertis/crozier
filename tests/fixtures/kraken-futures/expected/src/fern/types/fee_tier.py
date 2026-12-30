

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FeeTier(UniversalBaseModel):
    maker_fee: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="makerFee"),
        pydantic.Field(alias="makerFee", description="Percentage value of the maker fee in the tier."),
    ] = None
    """
    Percentage value of the maker fee in the tier.
    """

    taker_fee: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="takerFee"),
        pydantic.Field(alias="takerFee", description="Percentage value of the taker fee in the tier."),
    ] = None
    """
    Percentage value of the taker fee in the tier.
    """

    usd_volume: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="usdVolume"),
        pydantic.Field(alias="usdVolume", description="Minimum 30-day USD volume for the fee tier to be applicable."),
    ] = None
    """
    Minimum 30-day USD volume for the fee tier to be applicable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
