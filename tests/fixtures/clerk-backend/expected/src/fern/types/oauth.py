

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .clerk_error import ClerkError
from .oauth_status import OauthStatus
from .oauth_strategy import OauthStrategy


class Oauth(UniversalBaseModel):
    status: OauthStatus
    strategy: OauthStrategy
    external_verification_redirect_url: typing.Optional[str] = None
    error: typing.Optional[ClerkError] = None
    expire_at: int
    attempts: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
