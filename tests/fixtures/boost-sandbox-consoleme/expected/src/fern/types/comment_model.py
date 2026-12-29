

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_model import UserModel


class CommentModel(UniversalBaseModel):
    id: typing.Optional[str] = None
    timestamp: dt.datetime
    edited: typing.Optional[bool] = None
    last_modified: typing.Optional[dt.datetime] = None
    user_email: str
    user: typing.Optional[UserModel] = None
    text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
