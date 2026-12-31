

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .requester_deal_record_status import RequesterDealRecordStatus
from .signed_artifact import SignedArtifact


class RequesterDealRecord(UniversalBaseModel):
    """
    Runtime-side view of an outbound deal. Mirrors DealRecord but adds `provider_id` and `provider_url` from the local requester database.
    """

    deal_id: str
    idempotency_key: typing.Optional[str] = None
    provider_id: str
    provider_url: str
    status: RequesterDealRecordStatus
    workload_kind: str
    quote: SignedArtifact
    deal: SignedArtifact
    result: typing.Optional[typing.Dict[str, typing.Any]] = None
    result_hash: typing.Optional[str] = None
    error: typing.Optional[str] = None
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
