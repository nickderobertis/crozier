

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .xb_settlement_step_type import XbSettlementStepType


class XbSettlementConfigStep(UniversalBaseModel):
    step_type: typing_extensions.Annotated[
        XbSettlementStepType, FieldMetadata(alias="stepType"), pydantic.Field(alias="stepType")
    ]
    account_id: typing_extensions.Annotated[str, FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
