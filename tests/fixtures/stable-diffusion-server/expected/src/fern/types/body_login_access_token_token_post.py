

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BodyLoginAccessTokenTokenPost(UniversalBaseModel):
    client_id: typing.Optional[str] = None
    client_secret: typing.Optional[str] = None
    grant_type: typing.Optional[str] = None
    password: str
    scope: typing.Optional[str] = None
    username: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
