

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lltp_version import LltpVersion
from .participant_role import ParticipantRole
from .provider_id import ProviderId
from .provider_policies import ProviderPolicies
from .provider_webhooks import ProviderWebhooks
from .service_definition import ServiceDefinition


class ProviderManifest(UniversalBaseModel):
    lltp_version: LltpVersion
    provider_id: ProviderId
    provider_name: str
    roles: typing.List[ParticipantRole]
    public_keys: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Public key(s) used to sign messages from this provider
    """

    policies: typing.Optional[ProviderPolicies] = None
    webhooks: typing.Optional[ProviderWebhooks] = None
    services: typing.List[ServiceDefinition]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
