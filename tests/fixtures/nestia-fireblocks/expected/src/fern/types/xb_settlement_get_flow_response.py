

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .xb_settlement_flow_execution_model import XbSettlementFlowExecutionModel
from .xb_settlement_flow_preview_model import XbSettlementFlowPreviewModel


class XbSettlementGetFlowResponse(UniversalBaseModel):
    preview: typing.Optional[XbSettlementFlowPreviewModel] = None
    execution: typing.Optional[XbSettlementFlowExecutionModel] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
