

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CallerIdentity(UniversalBaseModel):
    name: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    a human readable name of the caller (e.g. user name, token name or email address)
    """

    org_id: str = pydantic.Field()
    """
    epilot organization id
    """

    user_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    epilot user id, when called by a user
    """

    token_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    token id, when called by API token
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
