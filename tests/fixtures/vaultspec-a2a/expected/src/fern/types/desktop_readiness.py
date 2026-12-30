

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .desktop_readiness_api_version import DesktopReadinessApiVersion
from .gateway_readiness import GatewayReadiness
from .liveness_state import LivenessState
from .provider_eligibility import ProviderEligibility
from .run_admission import RunAdmission
from .worker_lifecycle_state import WorkerLifecycleState


class DesktopReadiness(UniversalBaseModel):
    """
    The authenticated desktop readiness projection.

    Carries process and product identity alongside the five separate bounded
    readiness facts. The facts are never collapsed into a single boolean: a cold,
    startable worker leaves ``gateway_readiness`` ``ready`` while ``run_admission``
    stays ``deferred``, so gateway-readiness and execution-readiness remain
    distinct. Served only to an attach-authenticated caller.
    """

    api_version: typing.Optional[DesktopReadinessApiVersion] = None
    gateway_pid: int
    generation: str
    profile: str
    liveness: typing.Optional[LivenessState] = None
    gateway_readiness: GatewayReadiness
    worker_state: WorkerLifecycleState
    provider_eligibility: ProviderEligibility
    eligible_providers: typing.Optional[typing.List[str]] = None
    run_admission: RunAdmission
    reasons: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
