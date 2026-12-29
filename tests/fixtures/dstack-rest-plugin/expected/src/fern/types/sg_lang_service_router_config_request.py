

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sg_lang_service_router_config_request_policy import SgLangServiceRouterConfigRequestPolicy
from .sg_lang_service_router_config_request_type import SgLangServiceRouterConfigRequestType


class SgLangServiceRouterConfigRequest(UniversalBaseModel):
    type: typing.Optional[SgLangServiceRouterConfigRequestType] = pydantic.Field(default=None)
    """
    The router type
    """

    policy: typing.Optional[SgLangServiceRouterConfigRequestPolicy] = pydantic.Field(default=None)
    """
    The routing policy. Options: `random`, `round_robin`, `cache_aware`, `power_of_two`
    """

    pd_disaggregation: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable PD disaggregation mode for the SGLang router
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
