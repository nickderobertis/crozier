

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .xb_settlement_asset import XbSettlementAsset
from .xb_settlement_config_id import XbSettlementConfigId
from .xb_settlement_flow_steps_record import XbSettlementFlowStepsRecord


class XbSettlementFlowPreviewModel(UniversalBaseModel):
    flow_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="flowId"),
        pydantic.Field(alias="flowId", description="The unique id for the cross-border flow."),
    ]
    """
    The unique id for the cross-border flow.
    """

    config_id: typing_extensions.Annotated[
        XbSettlementConfigId, FieldMetadata(alias="configId"), pydantic.Field(alias="configId")
    ]
    conversion_rate: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="conversionRate"),
        pydantic.Field(
            alias="conversionRate", description="The conversion rate received from the on-ramp or off-ramp."
        ),
    ]
    """
    The conversion rate received from the on-ramp or off-ramp.
    """

    input_amount: typing_extensions.Annotated[
        XbSettlementAsset, FieldMetadata(alias="inputAmount"), pydantic.Field(alias="inputAmount")
    ]
    estimated_output_amount: typing_extensions.Annotated[
        XbSettlementAsset, FieldMetadata(alias="estimatedOutputAmount"), pydantic.Field(alias="estimatedOutputAmount")
    ]
    total_estimated_fee: typing_extensions.Annotated[
        XbSettlementAsset, FieldMetadata(alias="totalEstimatedFee"), pydantic.Field(alias="totalEstimatedFee")
    ]
    total_estimated_time: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="totalEstimatedTime"),
        pydantic.Field(
            alias="totalEstimatedTime", description="The total *estimated* time for executing the cross-border flow."
        ),
    ]
    """
    The total *estimated* time for executing the cross-border flow.
    """

    steps: XbSettlementFlowStepsRecord

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
