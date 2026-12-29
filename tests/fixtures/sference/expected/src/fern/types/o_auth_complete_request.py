

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .o_auth_complete_request_provider import OAuthCompleteRequestProvider


class OAuthCompleteRequest(UniversalBaseModel):
    provider: OAuthCompleteRequestProvider
    id_token: typing.Optional[str] = None
    access_token: typing.Optional[str] = None
    invite_token: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
