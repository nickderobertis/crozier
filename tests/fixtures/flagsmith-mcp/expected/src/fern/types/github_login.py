

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .github_login_sign_up_type import GithubLoginSignUpType
from .utm_data import UtmData


class GithubLogin(UniversalBaseModel):
    access_token: str = pydantic.Field()
    """
    Code or access token returned from the FE interaction with the third party login provider.
    """

    sign_up_type: typing.Optional[GithubLoginSignUpType] = pydantic.Field(default=None)
    """
    Provide information about how the user signed up (i.e. via invite or not)
    
    * `NO_INVITE` - No Invite
    * `INVITE_EMAIL` - Invite Email
    * `INVITE_LINK` - Invite Link
    """

    hubspot_cookie: typing.Optional[str] = None
    marketing_consent_given: typing.Optional[bool] = None
    utm_data: typing.Optional[UtmData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
