

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .xb_settlement_asset import XbSettlementAsset
from .xb_settlement_config_id import XbSettlementConfigId
from .xb_settlement_flow_execution_model_selected_conversion_slippage import (
    XbSettlementFlowExecutionModelSelectedConversionSlippage,
)
from .xb_settlement_flow_execution_status import XbSettlementFlowExecutionStatus
from .xb_settlement_flow_steps_execution_record import XbSettlementFlowStepsExecutionRecord


class XbSettlementFlowExecutionModel(UniversalBaseModel):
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
    input_amount: typing_extensions.Annotated[
        XbSettlementAsset, FieldMetadata(alias="inputAmount"), pydantic.Field(alias="inputAmount")
    ]
    output_amount: typing_extensions.Annotated[
        XbSettlementAsset, FieldMetadata(alias="outputAmount"), pydantic.Field(alias="outputAmount")
    ]
    total_fee: typing_extensions.Annotated[
        XbSettlementAsset, FieldMetadata(alias="totalFee"), pydantic.Field(alias="totalFee")
    ]
    initiated_at: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="initiatedAt"),
        pydantic.Field(alias="initiatedAt", description="The time the cross-border flow executed in epoch format."),
    ]
    """
    The time the cross-border flow executed in epoch format.
    """

    initiated_by: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="initiatedBy"),
        pydantic.Field(alias="initiatedBy", description="The id of the user which launched the flow"),
    ]
    """
    The id of the user which launched the flow
    """

    state: XbSettlementFlowExecutionStatus
    steps: XbSettlementFlowStepsExecutionRecord
    selected_conversion_slippage: typing_extensions.Annotated[
        XbSettlementFlowExecutionModelSelectedConversionSlippage,
        FieldMetadata(alias="selectedConversionSlippage"),
        pydantic.Field(
            alias="selectedConversionSlippage",
            description="Indicates the selected slippage used during the flow since override logic may have taken place.",
        ),
    ]
    """
    Indicates the selected slippage used during the flow since override logic may have taken place.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
