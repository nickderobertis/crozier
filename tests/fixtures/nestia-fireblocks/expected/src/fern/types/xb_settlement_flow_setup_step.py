

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .xb_settlement_asset import XbSettlementAsset


class XbSettlementFlowSetupStep(UniversalBaseModel):
    account_id: typing_extensions.Annotated[str, FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId")]
    input_amount: typing_extensions.Annotated[
        XbSettlementAsset, FieldMetadata(alias="inputAmount"), pydantic.Field(alias="inputAmount")
    ]
    output_amount: typing_extensions.Annotated[
        XbSettlementAsset, FieldMetadata(alias="outputAmount"), pydantic.Field(alias="outputAmount")
    ]
    estimated_fee_amount: typing_extensions.Annotated[
        XbSettlementAsset, FieldMetadata(alias="estimatedFeeAmount"), pydantic.Field(alias="estimatedFeeAmount")
    ]
    estimated_time: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="estimatedTime"),
        pydantic.Field(alias="estimatedTime", description="The estimated time for executing the step."),
    ]
    """
    The estimated time for executing the step.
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
