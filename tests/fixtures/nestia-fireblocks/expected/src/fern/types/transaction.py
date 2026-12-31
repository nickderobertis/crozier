

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .transaction_state import TransactionState


class Transaction(UniversalBaseModel):
    id: str
    state: TransactionState
    timestamp: typing.Optional[float] = None
    instruction_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="instructionId"), pydantic.Field(alias="instructionId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
