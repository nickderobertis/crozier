

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .o_auth_application import OAuthApplication


class OAuthApplicationWithSecret(OAuthApplication):
    client_secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    Empty if public client.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
