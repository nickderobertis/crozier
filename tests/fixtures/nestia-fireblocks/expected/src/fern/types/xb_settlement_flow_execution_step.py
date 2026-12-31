

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .xb_settlement_asset import XbSettlementAsset
from .xb_settlement_flow_execution_step_status import XbSettlementFlowExecutionStepStatus


class XbSettlementFlowExecutionStep(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    A unique id for the step execution
    """

    account_id: typing_extensions.Annotated[str, FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId")]
    status: XbSettlementFlowExecutionStepStatus
    input_amount: typing_extensions.Annotated[
        XbSettlementAsset, FieldMetadata(alias="inputAmount"), pydantic.Field(alias="inputAmount")
    ]
    output_amount: typing_extensions.Annotated[
        typing.Optional[XbSettlementAsset], FieldMetadata(alias="outputAmount"), pydantic.Field(alias="outputAmount")
    ] = None
    fee: typing.Optional[XbSettlementAsset] = None
    started_at: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="startedAt"),
        pydantic.Field(alias="startedAt", description="The step execution start time in epoch format."),
    ] = None
    """
    The step execution start time in epoch format.
    """

    completed_at: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="completedAt"),
        pydantic.Field(alias="completedAt", description="The step execution end time in epoch format."),
    ] = None
    """
    The step execution end time in epoch format.
    """

    is_sign_required: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isSignRequired"),
        pydantic.Field(
            alias="isSignRequired", description="Whether or not signing is required for executing the step."
        ),
    ]
    """
    Whether or not signing is required for executing the step.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
