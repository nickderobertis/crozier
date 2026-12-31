

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CurrentUserProfile(UniversalBaseModel):
    id: str
    email: typing.Optional[str] = None
    display_name: typing.Optional[str] = None
    avatar_url: typing.Optional[str] = None
    full_name: typing.Optional[str] = None
    new_email: typing.Optional[str] = None
    created_at: dt.datetime
    default_workspace_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
