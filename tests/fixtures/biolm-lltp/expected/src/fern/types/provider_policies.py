

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_id import ProviderId


class ProviderPolicies(UniversalBaseModel):
    terms_url: typing.Optional[str] = None
    privacy_url: typing.Optional[str] = None
    data_policy_url: typing.Optional[str] = None
    trusted_screeners: typing.Optional[typing.List[ProviderId]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
