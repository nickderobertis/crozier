

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .participant import Participant


class Customer(UniversalBaseModel):
    """
    Customer information.
    """

    uid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Customer UID in the UDS.
    """

    avatar: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL of user profile picture.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Customer name."),
    ] = None
    """
    Customer name.
    """

    gender: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gender.
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    Customer phone number.
    """

    birth_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="birthDate"),
        pydantic.Field(alias="birthDate", description="Customer birth date."),
    ] = None
    """
    Customer birth date.
    """

    participant: typing.Optional[Participant] = None
    channel_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="channelName"),
        pydantic.Field(alias="channelName", description="Traffic source."),
    ] = None
    """
    Traffic source.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Customer email.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
