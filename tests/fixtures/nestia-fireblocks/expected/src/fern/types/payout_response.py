

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .payment_account_response import PaymentAccountResponse
from .payout_init_method import PayoutInitMethod
from .payout_instruction_response import PayoutInstructionResponse
from .payout_state import PayoutState
from .payout_status import PayoutStatus


class PayoutResponse(UniversalBaseModel):
    payout_id: typing_extensions.Annotated[str, FieldMetadata(alias="payoutId"), pydantic.Field(alias="payoutId")]
    payment_account: typing_extensions.Annotated[
        PaymentAccountResponse, FieldMetadata(alias="paymentAccount"), pydantic.Field(alias="paymentAccount")
    ]
    created_at: typing_extensions.Annotated[float, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    state: PayoutState
    status: PayoutStatus
    reason_of_failure: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reasonOfFailure"),
        pydantic.Field(
            alias="reasonOfFailure",
            description="<ul> \n<li> INSUFFICIENT_BALANCE</li>\n<li> SOURCE_TRANSLATION</li>\n<li> SOURCE_NOT_UNIQUE</li>\n<li> SOURCE_NOT_FOUND</li>\n<li> SOURCE_TYPE_NOT_SUPPORTED</li>\n<li> EMPTY_SOURCE</li>\n<li> DESTINATION_TRANSLATION</li>\n<li> DESTINATION_NOT_UNIQUE</li>\n<li> DESTINATION_NOT_FOUND</li>\n<li> EMPTY_DESTINATION</li>\n<li> PARSING </li>\n<li> UNKNOWN</li>\n<li> FIREBLOCKS_CLIENT</li>\n<li> TRANSACTION_SUBMISSION</li>\n</ul>",
        ),
    ] = None
    """
    <ul> 
    <li> INSUFFICIENT_BALANCE</li>
    <li> SOURCE_TRANSLATION</li>
    <li> SOURCE_NOT_UNIQUE</li>
    <li> SOURCE_NOT_FOUND</li>
    <li> SOURCE_TYPE_NOT_SUPPORTED</li>
    <li> EMPTY_SOURCE</li>
    <li> DESTINATION_TRANSLATION</li>
    <li> DESTINATION_NOT_UNIQUE</li>
    <li> DESTINATION_NOT_FOUND</li>
    <li> EMPTY_DESTINATION</li>
    <li> PARSING </li>
    <li> UNKNOWN</li>
    <li> FIREBLOCKS_CLIENT</li>
    <li> TRANSACTION_SUBMISSION</li>
    </ul>
    """

    init_method: typing_extensions.Annotated[
        typing.Optional[PayoutInitMethod], FieldMetadata(alias="initMethod"), pydantic.Field(alias="initMethod")
    ] = None
    instruction_set: typing_extensions.Annotated[
        typing.List[PayoutInstructionResponse],
        FieldMetadata(alias="instructionSet"),
        pydantic.Field(alias="instructionSet"),
    ]
    report_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="reportUrl"), pydantic.Field(alias="reportUrl")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
