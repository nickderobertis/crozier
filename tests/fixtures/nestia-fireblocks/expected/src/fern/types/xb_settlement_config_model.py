

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .xb_settlement_config_id import XbSettlementConfigId
from .xb_settlement_config_steps_record import XbSettlementConfigStepsRecord
from .xb_settlement_conversion_slippage_basis_points import XbSettlementConversionSlippageBasisPoints
from .xb_settlement_corridor_id import XbSettlementCorridorId


class XbSettlementConfigModel(UniversalBaseModel):
    config_id: typing_extensions.Annotated[
        XbSettlementConfigId, FieldMetadata(alias="configId"), pydantic.Field(alias="configId")
    ]
    corridor_id: typing_extensions.Annotated[
        XbSettlementCorridorId, FieldMetadata(alias="corridorId"), pydantic.Field(alias="corridorId")
    ]
    name: str = pydantic.Field()
    """
    The name for the cross-border ettlement configuration
    """

    steps: XbSettlementConfigStepsRecord
    conversion_slippage_basis_points: typing_extensions.Annotated[
        XbSettlementConversionSlippageBasisPoints,
        FieldMetadata(alias="conversionSlippageBasisPoints"),
        pydantic.Field(alias="conversionSlippageBasisPoints"),
    ]
    created_at: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The creation time in epoch format."),
    ]
    """
    The creation time in epoch format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
