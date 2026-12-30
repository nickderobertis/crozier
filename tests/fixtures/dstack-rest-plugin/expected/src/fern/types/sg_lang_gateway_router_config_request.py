

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sg_lang_gateway_router_config_request_policy import SgLangGatewayRouterConfigRequestPolicy
from .sg_lang_gateway_router_config_request_type import SgLangGatewayRouterConfigRequestType


class SgLangGatewayRouterConfigRequest(UniversalBaseModel):
    """
    Gateway-level router configuration. type and policy only. pd_disaggregation is service-level.
    """

    type: typing.Optional[SgLangGatewayRouterConfigRequestType] = pydantic.Field(default=None)
    """
    The router type enabled on this gateway.
    """

    policy: typing.Optional[SgLangGatewayRouterConfigRequestPolicy] = pydantic.Field(default=None)
    """
    The routing policy. Deprecated: prefer setting policy in the service's router config. Options: `random`, `round_robin`, `cache_aware`, `power_of_two`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
