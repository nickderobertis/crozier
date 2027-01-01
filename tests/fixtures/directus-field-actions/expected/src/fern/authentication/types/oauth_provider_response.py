

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .oauth_provider_response_data import OauthProviderResponseData


class OauthProviderResponse(UniversalBaseModel):
    public: typing.Optional[bool] = None
    data: typing.Optional[OauthProviderResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
