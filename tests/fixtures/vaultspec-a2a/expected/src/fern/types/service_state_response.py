

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .desktop_readiness import DesktopReadiness
from .service_state_response_api_version import ServiceStateResponseApiVersion
from .worker_connection_status import WorkerConnectionStatus


class ServiceStateResponse(UniversalBaseModel):
    """
    Backend-served readiness for the A2A service (service-state verb).

    Distinguishes three truths the Rust backend must not conflate: the process is
    ``alive`` (it answered), the service ``can_accept_run`` (dependencies are
    ready), and - separately, via presets-list eligibility - whether a chosen
    authoring preset is runnable. A live HTTP process is not evidence that a run
    can start, so ``status`` is derived from real dependency probes rather than
    hardcoded.
    """

    api_version: typing.Optional[ServiceStateResponseApiVersion] = None
    service_version: str
    status: str
    alive: typing.Optional[bool] = None
    ready: bool
    can_accept_run: bool
    gateway_pid: int
    gateway_lifetime_id: typing.Optional[str] = None
    worker_status: typing.Optional[WorkerConnectionStatus] = None
    worker_connected: typing.Optional[bool] = None
    worker_paired_gateway_lifetime: typing.Optional[str] = None
    worker_generation: typing.Optional[str] = None
    circuit_breaker: typing.Optional[str] = None
    database_backend: typing.Optional[str] = None
    checkpoint_backend: typing.Optional[str] = None
    database_ready: typing.Optional[bool] = None
    checkpoint_ready: typing.Optional[bool] = None
    worker_ready: typing.Optional[bool] = None
    authoring_backend_reachable: typing.Optional[bool] = None
    active_run_capacity: typing.Optional[int] = None
    probe_elapsed_ms: typing.Optional[int] = None
    degraded_reasons: typing.Optional[typing.List[str]] = None
    routes: typing.Optional[typing.List[str]] = None
    readiness: typing.Optional[DesktopReadiness] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
