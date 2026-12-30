

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CurrentUser(UniversalBaseModel):
    username: str
    email: str
    email_verified: bool
    role: str
    full_name: typing.Optional[str] = None
    affiliation: typing.Optional[str] = None
    position: typing.Optional[str] = None
    pi_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
