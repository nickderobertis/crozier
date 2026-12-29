

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeProductFinanceRatePropertiesTiersItemLtvTierDetailsItem(UniversalBaseModel):
    ltv_start: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="LTVStart"),
        pydantic.Field(alias="LTVStart", description="Start rate for LTV Tier"),
    ] = None
    """
    Start rate for LTV Tier
    """

    ltv_end: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="LTVEnd"),
        pydantic.Field(alias="LTVEnd", description="End rate for LTV Tier"),
    ] = None
    """
    End rate for LTV Tier
    """

    tier_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="TierRate"),
        pydantic.Field(alias="TierRate", description="The tier rate."),
    ] = None
    """
    The tier rate.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
