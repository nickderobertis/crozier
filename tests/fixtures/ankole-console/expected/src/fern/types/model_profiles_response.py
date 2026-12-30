

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_hosted_capabilities import ProviderHostedCapabilities


class ModelProfilesResponse(UniversalBaseModel):
    model_profiles: typing.Dict[str, typing.Any]
    provider_hosted: ProviderHostedCapabilities

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
