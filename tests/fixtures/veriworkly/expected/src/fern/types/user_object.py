

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_object_count import UserObjectCount


class UserObject(UniversalBaseModel):
    id: str
    name: typing.Optional[str] = None
    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    Null until the user claims one. Immutable once set, and required before any share link can
    be created.
    """

    email: str
    email_verified: typing_extensions.Annotated[
        bool, FieldMetadata(alias="emailVerified"), pydantic.Field(alias="emailVerified")
    ]
    auto_sync_enabled: typing_extensions.Annotated[
        bool, FieldMetadata(alias="autoSyncEnabled"), pydantic.Field(alias="autoSyncEnabled")
    ]
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]
    count: typing_extensions.Annotated[
        UserObjectCount,
        FieldMetadata(alias="_count"),
        pydantic.Field(alias="_count", description="Relational counts for the user's own records."),
    ]
    """
    Relational counts for the user's own records.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
