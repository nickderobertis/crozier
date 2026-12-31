

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .notification_sub_type import NotificationSubType
from .notification_type import NotificationType


class Notification(UniversalBaseModel):
    """
    User-facing notification raised against an errand. Mutable: callers acknowledge (acknowledged=true) when the recipient has seen it; expired notifications are purged by a background job.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier
    """

    errand_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errandId"),
        pydantic.Field(
            alias="errandId", description="Id of the errand the notification belongs to (server-assigned from path)"
        ),
    ] = None
    """
    Id of the errand the notification belongs to (server-assigned from path)
    """

    owner_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ownerId"),
        pydantic.Field(
            alias="ownerId", description="User id of the recipient (the user who should see this notification)"
        ),
    ] = None
    """
    User id of the recipient (the user who should see this notification)
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(
            alias="createdBy",
            description="User or system id that produced the notification. Automatically acknowledged if equal to ownerId.",
        ),
    ] = None
    """
    User or system id that produced the notification. Automatically acknowledged if equal to ownerId.
    """

    type: typing.Optional[NotificationType] = pydantic.Field(default=None)
    """
    Notification type
    """

    type_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeDisplayName"),
        pydantic.Field(alias="typeDisplayName", description="Swedish display name for the notification type"),
    ] = None
    """
    Swedish display name for the notification type
    """

    sub_type: typing_extensions.Annotated[
        typing.Optional[NotificationSubType],
        FieldMetadata(alias="subType"),
        pydantic.Field(alias="subType", description="Notification sub-type"),
    ] = None
    """
    Notification sub-type
    """

    sub_type_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subTypeDisplayName"),
        pydantic.Field(alias="subTypeDisplayName", description="Swedish display name for the notification sub-type"),
    ] = None
    """
    Swedish display name for the notification sub-type
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short human-readable description
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional longer content / body
    """

    acknowledged: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Acknowledgement state. On PATCH, null leaves the value unchanged; true/false sets it. The bulk-acknowledge endpoint flips this to true for every notification on an errand.
    """

    expires: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp after which the notification is eligible for cleanup (server-assigned)
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation timestamp (server-assigned)
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Last-modified timestamp (server-assigned)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
