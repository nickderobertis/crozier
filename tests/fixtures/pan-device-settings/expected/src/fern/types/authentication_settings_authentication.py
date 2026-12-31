

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuthenticationSettingsAuthentication(UniversalBaseModel):
    authentication_profile: typing.Optional[str] = pydantic.Field(default=None)
    """
    Authentication profile
    """

    certificate_profile: typing.Optional[str] = pydantic.Field(default=None)
    """
    Certificate profile
    """

    accounting_server_profile: typing.Optional[str] = pydantic.Field(default=None)
    """
    Accounting server profile
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
