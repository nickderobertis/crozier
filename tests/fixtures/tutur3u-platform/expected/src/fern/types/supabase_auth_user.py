

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SupabaseAuthUser(UniversalBaseModel):
    id: typing.Optional[str] = None
    email: typing.Optional[str] = None
    aud: typing.Optional[str] = None
    app_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    user_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
