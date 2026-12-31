

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_hosted_trial_preflight_response_authorized_scope import GetHostedTrialPreflightResponseAuthorizedScope
from .get_hosted_trial_preflight_response_required_client_capabilities import (
    GetHostedTrialPreflightResponseRequiredClientCapabilities,
)
from .get_hosted_trial_preflight_response_session_pool import GetHostedTrialPreflightResponseSessionPool


class GetHostedTrialPreflightResponse(UniversalBaseModel):
    service: str
    public_ingress: str
    session_pool: GetHostedTrialPreflightResponseSessionPool
    authorized_scope: GetHostedTrialPreflightResponseAuthorizedScope
    required_client_capabilities: GetHostedTrialPreflightResponseRequiredClientCapabilities
    public_hosted_proof_services: typing.List[str]
    non_demo_services: str
    chat_only_fallback: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
