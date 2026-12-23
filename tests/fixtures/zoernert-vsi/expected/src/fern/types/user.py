

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_tier import UserTier


class User(UniversalBaseModel):
    id: typing.Optional[int] = None
    username: typing.Optional[str] = None
    email: typing.Optional[str] = None
    is_admin: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isAdmin"), pydantic.Field(alias="isAdmin")
    ] = None
    tier: typing.Optional[UserTier] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    last_login: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastLogin"), pydantic.Field(alias="lastLogin")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
