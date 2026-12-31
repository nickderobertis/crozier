

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sol_transaction_data_transaction_message_header import SolTransactionDataTransactionMessageHeader
from .sol_transaction_data_transaction_message_instructions_item import (
    SolTransactionDataTransactionMessageInstructionsItem,
)


class SolTransactionDataTransactionMessage(UniversalBaseModel):
    """
    Message details of the transaction
    """

    header: typing.Optional[SolTransactionDataTransactionMessageHeader] = pydantic.Field(default=None)
    """
    Header of the transaction message
    """

    account_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="accountKeys"),
        pydantic.Field(alias="accountKeys", description="Account keys involved in the transaction"),
    ] = None
    """
    Account keys involved in the transaction
    """

    recent_blockhash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="recentBlockhash"),
        pydantic.Field(alias="recentBlockhash", description="Recent blockhash used in the transaction"),
    ] = None
    """
    Recent blockhash used in the transaction
    """

    instructions: typing.Optional[typing.List[SolTransactionDataTransactionMessageInstructionsItem]] = pydantic.Field(
        default=None
    )
    """
    Instructions for the transaction
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
