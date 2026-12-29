

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_eligibility import ProviderEligibility
from .run_admission import RunAdmission
from .run_prepare_response_api_version import RunPrepareResponseApiVersion
from .run_prepare_response_stage import RunPrepareResponseStage
from .worker_lifecycle_state import WorkerLifecycleState


class RunPrepareResponse(UniversalBaseModel):
    """
    Acknowledge a prepared admission reservation.

    Returned by the ``prepare`` stage of run-start. It carries the server-minted
    reservation identity a later ``commit`` binds to, its non-secret run-scoped
    lease identity, the bounded validated set of roles that commit's actor-token
    bundle must cover, and the reservation's hard expiry. The three readiness
    facts report why admission is or is not
    execution-ready right now. No durable run exists yet and no token was
    accepted; a reservation that is never committed simply expires.
    """

    api_version: typing.Optional[RunPrepareResponseApiVersion] = None
    stage: typing.Optional[RunPrepareResponseStage] = None
    reservation_id: str
    lease_id: str
    required_roles: typing.Optional[typing.List[str]] = None
    expires_at: str
    worker_state: WorkerLifecycleState
    provider_eligibility: ProviderEligibility
    run_admission: RunAdmission
    reasons: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
