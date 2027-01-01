

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deal_record_status import DealRecordStatus
from .signed_artifact import SignedArtifact


class DealRecord(UniversalBaseModel):
    """
    Provider-side view of a deal. Returned by the provider-port deal endpoints. `status` progresses through: `accepted` -> `payment_pending` -> `running` -> `result_ready` | `settlement_pending` | `succeeded` | `failed` | `rejected`. `settlement_pending` is runtime-local and means execution failed but external settlement is not yet proven terminal; no signed receipt exists in that state.
    """

    deal_id: str
    idempotency_key: typing.Optional[str] = None
    status: DealRecordStatus
    workload_kind: str
    deal: SignedArtifact
    quote: SignedArtifact
    result: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Execution result payload, present when status is `result_ready` or `succeeded`.
    """

    result_hash: typing.Optional[str] = None
    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Failure description, present when status is `failed` or `rejected`.
    """

    receipt: typing.Optional[SignedArtifact] = None
    created_at: int
    updated_at: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
