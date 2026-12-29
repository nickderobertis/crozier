

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vp_token import VpToken


class Oid4VpAuthorizationResponse(UniversalBaseModel):
    vp_token: VpToken = pydantic.Field()
    """
    VP Token with credential ID to presentations mapping
    """

    state: str = pydantic.Field()
    """
    State parameter from the authorization request
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
