

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .instruction_amount import InstructionAmount
from .payee_account_response import PayeeAccountResponse
from .payout_instruction_state import PayoutInstructionState
from .transaction import Transaction


class PayoutInstructionResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    payee_account: typing_extensions.Annotated[
        PayeeAccountResponse, FieldMetadata(alias="payeeAccount"), pydantic.Field(alias="payeeAccount")
    ]
    amount: InstructionAmount
    state: PayoutInstructionState
    transactions: typing.List[Transaction]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
