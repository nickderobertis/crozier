

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeProductDepositRatesRateDetailsItemAnnualRateRange(UniversalBaseModel):
    """
    When a rate range applies
    """

    min_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="MinRate"),
        pydantic.Field(alias="MinRate", description="The minimum rate that could apply"),
    ] = None
    """
    The minimum rate that could apply
    """

    max_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="MaxRate"),
        pydantic.Field(alias="MaxRate", description="The maximum rate that could apply"),
    ] = None
    """
    The maximum rate that could apply
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
