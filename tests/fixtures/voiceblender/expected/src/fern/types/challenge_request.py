

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ChallengeRequest(UniversalBaseModel):
    realm: str
    username: typing.Optional[str] = None
    password: typing.Optional[str] = None
    ha1: typing.Optional[str] = None
    algorithm: typing.Optional[str] = None
    qop: typing.Optional[typing.List[str]] = None
    max_expires: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
