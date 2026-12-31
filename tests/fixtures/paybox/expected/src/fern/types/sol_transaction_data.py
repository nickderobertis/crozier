

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sol_transaction_data_meta import SolTransactionDataMeta
from .sol_transaction_data_transaction import SolTransactionDataTransaction


class SolTransactionData(UniversalBaseModel):
    block_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="blockTime"),
        pydantic.Field(alias="blockTime", description="Time at which the block was created"),
    ] = None
    """
    Time at which the block was created
    """

    meta: typing.Optional[SolTransactionDataMeta] = pydantic.Field(default=None)
    """
    Metadata related to the transaction
    """

    slot: typing.Optional[int] = pydantic.Field(default=None)
    """
    Slot number of the transaction
    """

    transaction: typing.Optional[SolTransactionDataTransaction] = pydantic.Field(default=None)
    """
    Transaction details
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
