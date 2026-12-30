

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .link import Link
from .time_stamp import TimeStamp


class ExpiryNotification(UniversalBaseModel):
    notification_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="notificationType"),
        pydantic.Field(alias="notificationType", description='Shall be set to "ExpiryNotification".'),
    ]
    """
    Shall be set to "ExpiryNotification".
    """

    time_stamp: typing_extensions.Annotated[
        typing.Optional[TimeStamp],
        FieldMetadata(alias="timeStamp"),
        pydantic.Field(alias="timeStamp", description="Date and time of the generation of the notification"),
    ] = None
    """
    Date and time of the generation of the notification
    """

    links: typing_extensions.Annotated[Link, FieldMetadata(alias="_links"), pydantic.Field(alias="_links")]
    expiry_deadline: typing_extensions.Annotated[
        TimeStamp,
        FieldMetadata(alias="expiryDeadline"),
        pydantic.Field(alias="expiryDeadline", description="The boundary value setting in the subscription request."),
    ]
    """
    The boundary value setting in the subscription request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
