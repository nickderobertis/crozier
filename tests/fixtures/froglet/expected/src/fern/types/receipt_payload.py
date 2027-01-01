

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .execution_limits import ExecutionLimits
from .receipt_payload_executor import ReceiptPayloadExecutor
from .receipt_payload_settlement_refs import ReceiptPayloadSettlementRefs


class ReceiptPayload(UniversalBaseModel):
    """
    Payload inside a `receipt` SignedArtifact. Issued by the provider after execution. Attests execution outcome, settlement legs, and resource usage.
    """

    provider_id: str
    requester_id: str
    deal_hash: str
    quote_hash: str
    extension_refs: typing.Optional[typing.List[str]] = None
    acceptance_ref: typing.Optional[str] = None
    started_at: typing.Optional[int] = None
    finished_at: int
    deal_state: str
    execution_state: str
    settlement_state: str
    result_hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    SHA-256 of the canonical result JSON.
    """

    confidential_session_hash: typing.Optional[str] = None
    result_envelope_hash: typing.Optional[str] = None
    result_format: typing.Optional[str] = None
    executor: ReceiptPayloadExecutor = pydantic.Field()
    """
    Runtime context in which the workload was executed.
    """

    limits_applied: ExecutionLimits
    settlement_refs: ReceiptPayloadSettlementRefs = pydantic.Field()
    """
    Settlement method and per-leg state at receipt issuance time.
    """

    failure_code: typing.Optional[str] = None
    failure_message: typing.Optional[str] = None
    result_ref: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
