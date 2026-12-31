

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_role import UserRole
from .user_status import UserStatus
from .user_type import UserType


class User(UniversalBaseModel):
    """
    Representation of a user within a tailnet.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for the user.
    Supply this value wherever {userId} is indicated in an endpoint.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="The name of the user."),
    ] = None
    """
    The name of the user.
    """

    login_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="loginName"),
        pydantic.Field(alias="loginName", description="The emailish login name of the user."),
    ] = None
    """
    The emailish login name of the user.
    """

    profile_pic_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profilePicUrl"),
        pydantic.Field(alias="profilePicUrl", description="The profile pic URL for the user."),
    ] = None
    """
    The profile pic URL for the user.
    """

    tailnet_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tailnetId"),
        pydantic.Field(alias="tailnetId", description="The tailnet that owns the user."),
    ] = None
    """
    The tailnet that owns the user.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time the user joined their tailnet.
    """

    type: typing.Optional[UserType] = pydantic.Field(default=None)
    """
    The type of relation this user has to the tailnet associated with the request.
    """

    role: typing.Optional[UserRole] = pydantic.Field(default=None)
    """
    The role of the user. Learn more about [user roles](kb/1138/user-roles).
    """

    status: typing.Optional[UserStatus] = pydantic.Field(default=None)
    """
    The status of the user.
    """

    device_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="deviceCount"),
        pydantic.Field(alias="deviceCount", description="Number of devices the user owns."),
    ] = None
    """
    Number of devices the user owns.
    """

    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSeen"),
        pydantic.Field(
            alias="lastSeen",
            description="The later of either:\n- The last time any of the user's nodes were connected to the network.\n- The last time the user authenticated to any tailscale service, including the admin panel.",
        ),
    ] = None
    """
    The later of either:
    - The last time any of the user's nodes were connected to the network.
    - The last time the user authenticated to any tailscale service, including the admin panel.
    """

    currently_connected: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="currentlyConnected"),
        pydantic.Field(
            alias="currentlyConnected",
            description="`true` when the user has a node currently connected to the control server.",
        ),
    ] = None
    """
    `true` when the user has a node currently connected to the control server.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
