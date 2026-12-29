

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .backend_type import BackendType
from .gateway_configuration_request_certificate import GatewayConfigurationRequestCertificate
from .gateway_configuration_request_type import GatewayConfigurationRequestType
from .sg_lang_gateway_router_config_request import SgLangGatewayRouterConfigRequest


class GatewayConfigurationRequest(UniversalBaseModel):
    type: typing.Optional[GatewayConfigurationRequestType] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The gateway name
    """

    default: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Make the gateway default
    """

    backend: BackendType = pydantic.Field()
    """
    The gateway backend
    """

    region: str = pydantic.Field()
    """
    The gateway region
    """

    instance_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Backend-specific instance type to use for the gateway instance. Omit to use the backend's default, which is typically a small non-GPU instance
    """

    router: typing.Optional[SgLangGatewayRouterConfigRequest] = pydantic.Field(default=None)
    """
    The router configuration for this gateway. E.g. `{ type: sglang, policy: round_robin }`.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    The gateway wildcard domain name, e.g. `example.com`. Service domain names are constructed as `<run name>.<gateway domain`. The domain name can use the `${{ run.project_name }}` variable to include the service’s project name
    """

    public_ip: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allocate public IP for the gateway
    """

    certificate: typing.Optional[GatewayConfigurationRequestCertificate] = pydantic.Field(default=None)
    """
    The SSL certificate configuration. Set to `null` to disable. Defaults to `type: lets-encrypt`
    """

    replicas: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of gateway replicas. Defaults to `1`
    """

    tags: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    The custom tags to associate with the gateway. The tags are also propagated to the underlying backend resources. If there is a conflict with backend-level tags, does not override them
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
