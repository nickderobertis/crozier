

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApiCredential(UniversalBaseModel):
    """
    An object represents API user in CallFire system. Use /me/api/credentials endpoint to manage API users on your account
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is credential enabled
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of an API credential
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name of an API credential
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    A password for credential
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    Username for credential
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
