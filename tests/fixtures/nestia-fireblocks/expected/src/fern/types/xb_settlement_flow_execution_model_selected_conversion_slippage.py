

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .xb_settlement_flow_selected_conversion_slippage_reason import XbSettlementFlowSelectedConversionSlippageReason


class XbSettlementFlowExecutionModelSelectedConversionSlippage(UniversalBaseModel):
    """
    Indicates the selected slippage used during the flow since override logic may have taken place.
    """

    basis_points: typing_extensions.Annotated[
        float, FieldMetadata(alias="basisPoints"), pydantic.Field(alias="basisPoints")
    ]
    reason: XbSettlementFlowSelectedConversionSlippageReason

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
