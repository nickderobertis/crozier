

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .hex_string import HexString
from .operation_status import OperationStatus
from .operation_type import OperationType


class OperationAttempt(UniversalBaseModel):
    """
    One operator-initiated on-chain operation attempt from the persistent audit trail. Failed attempts mostly never reach the chain (rejected at gas estimation), so this trail is their only durable record.
    """

    id: int = pydantic.Field()
    """
    Monotonic attempt id (higher = newer)
    """

    op_type: typing_extensions.Annotated[OperationType, FieldMetadata(alias="opType"), pydantic.Field(alias="opType")]
    target: str = pydantic.Field()
    """
    Primary resource the operation acted on: ISIN, auction id, address, or bank name
    """

    status: OperationStatus
    tx_hash: typing_extensions.Annotated[
        typing.Optional[HexString],
        FieldMetadata(alias="txHash"),
        pydantic.Field(
            alias="txHash",
            description="Transaction hash when one was broadcast; null when gas estimation rejected the send before broadcast or the operation spans multiple transactions",
        ),
    ] = None
    """
    Transaction hash when one was broadcast; null when gas estimation rejected the send before broadcast or the operation spans multiple transactions
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Decoded revert reason or failure message; null on success
    """

    detail: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Small operation-specific payload (amounts as strings, counts)
    """

    created_at: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Attempt timestamp (unix seconds, server clock)"),
    ]
    """
    Attempt timestamp (unix seconds, server clock)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
