

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .device_invite_accepted_by import DeviceInviteAcceptedBy


class DeviceInvite(UniversalBaseModel):
    """
    A device invite is an invitation that shares a device with an external
    user (a user not in the device's tailnet).

    Each device invite has a unique ID that is used to identify the invite
    in API calls. You can find all device invite IDs for a particular device
    by [listing all device invites](#tag/deviceinvites/POST/device/{deviceId}/device-invites)
    for a device.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for the invite.
    Supply this value wherever {deviceInviteId} is indicated in the endpoint.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The creation time of the invite.
    """

    tailnet_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tailnetId"),
        pydantic.Field(alias="tailnetId", description="The ID of the tailnet to which the shared device belongs."),
    ] = None
    """
    The ID of the tailnet to which the shared device belongs.
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(alias="deviceId", description="The ID of the device being shared."),
    ] = None
    """
    The ID of the device being shared.
    """

    sharer_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sharerId"),
        pydantic.Field(alias="sharerId", description="The ID of the user who created the share invite."),
    ] = None
    """
    The ID of the user who created the share invite.
    """

    multi_use: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="multiUse"),
        pydantic.Field(
            alias="multiUse", description="Specifies whether this device invite can be accepted\nmore than once."
        ),
    ] = None
    """
    Specifies whether this device invite can be accepted
    more than once.
    """

    allow_exit_node: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowExitNode"),
        pydantic.Field(
            alias="allowExitNode",
            description="Specifies whether the invited user is able to use the\ndevice as an exit node when the device is advertising as one.",
        ),
    ] = None
    """
    Specifies whether the invited user is able to use the
    device as an exit node when the device is advertising as one.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The email to which the invite was sent.
    If empty, the invite was not emailed to anyone,
    but the inviteUrl can be shared manually.
    """

    last_email_sent_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastEmailSentAt"),
        pydantic.Field(
            alias="lastEmailSentAt",
            description="The last time the invite was attempted to be sent to Email.\nOnly ever set if `email` is not empty.",
        ),
    ] = None
    """
    The last time the invite was attempted to be sent to Email.
    Only ever set if `email` is not empty.
    """

    invite_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inviteUrl"),
        pydantic.Field(
            alias="inviteUrl",
            description="The link to accept the invite.\nAnyone with this link can accept the invite.\nIt is not restricted to the person to which the invite was emailed.",
        ),
    ] = None
    """
    The link to accept the invite.
    Anyone with this link can accept the invite.
    It is not restricted to the person to which the invite was emailed.
    """

    accepted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    `true` when the share invite has been accepted.
    """

    accepted_by: typing_extensions.Annotated[
        typing.Optional[DeviceInviteAcceptedBy],
        FieldMetadata(alias="acceptedBy"),
        pydantic.Field(
            alias="acceptedBy",
            description="Set when the invite has been accepted.\nIt holds information about the user who accepted the share invite.",
        ),
    ] = None
    """
    Set when the invite has been accepted.
    It holds information about the user who accepted the share invite.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
