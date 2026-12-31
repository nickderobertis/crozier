

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sol_transaction_data_transaction_message import SolTransactionDataTransactionMessage


class SolTransactionDataTransaction(UniversalBaseModel):
    """
    Transaction details
    """

    message: typing.Optional[SolTransactionDataTransactionMessage] = pydantic.Field(default=None)
    """
    Message details of the transaction
    """

    signatures: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Signatures of the transaction
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
