

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.url import Url
from .get_authinfo_response_auth_method import GetAuthinfoResponseAuthMethod
from .get_authinfo_response_permissions import GetAuthinfoResponsePermissions


class GetAuthinfoResponse(UniversalBaseModel):
    api_key_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reference to the static API key (/api/keys) used to authenticate this request (when auth_method=static_api_key)
    """

    auth_method: typing.Optional[GetAuthinfoResponseAuthMethod] = pydantic.Field(default=None)
    """
    What kind of authentication was used
    """

    authenticated: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not you are authenticated
    """

    permissions: typing.Optional[GetAuthinfoResponsePermissions] = None
    url: typing.Optional[Url] = None
    user_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reference to the user account (/api/users) used to authenticate this request (when auth_method=user_session)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
