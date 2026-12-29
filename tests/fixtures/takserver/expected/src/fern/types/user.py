

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_connection_type import UserConnectionType


class User(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    connection_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="connectionId"), pydantic.Field(alias="connectionId")
    ] = None
    connection_type: typing_extensions.Annotated[
        typing.Optional[UserConnectionType],
        FieldMetadata(alias="connectionType"),
        pydantic.Field(alias="connectionType"),
    ] = None
    address: typing.Optional[str] = None
    created: typing.Optional[dt.datetime] = None
    authorities: typing.Optional[typing.List[str]] = None
    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
