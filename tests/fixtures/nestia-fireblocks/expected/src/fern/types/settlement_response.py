

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class SettlementResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    initiator: typing.Optional[str] = None
    exchange_reply: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="exchangeReply"), pydantic.Field(alias="exchangeReply")
    ] = None
    fireblocks_initiated_transactions: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="fireblocksInitiatedTransactions"),
        pydantic.Field(alias="fireblocksInitiatedTransactions"),
    ] = None
    exchange_requested_transactions: typing_extensions.Annotated[
        typing.Optional["SettlementResponse"],
        FieldMetadata(alias="exchangeRequestedTransactions"),
        pydantic.Field(alias="exchangeRequestedTransactions"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(SettlementResponse)
