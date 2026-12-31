

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .device_client_connectivity import DeviceClientConnectivity
from .device_distro import DeviceDistro
from .device_posture_identity import DevicePostureIdentity


class Device(UniversalBaseModel):
    """
    A Tailscale device (sometimes referred to as *node* or *machine*), is any computer or mobile device that joins a tailnet.

    Each device has a unique ID (`nodeId` in the schema below) that is used to identify the device in API calls.
    This ID can be found by going to the [Machines](https://login.tailscale.com/admin/machines) page in the admin console,
    selecting the relevant device, then finding the ID in the Machine Details section.
    You can also [list all devices](#tag/devices/get/tailnet/{tailnet}/devices) in the tailnet to get their `nodeId` values.
    """

    addresses: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of Tailscale IP addresses for the device,
    including both IPv4 (formatted as 100.x.y.z)
    and IPv6 (formatted as fd7a:115c:a1e0:a:b:c:d:e) addresses.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The legacy identifier for a device; you
    can supply this value wherever {deviceId} is indicated in the
    endpoint. Note that although "id" is still accepted, "nodeId" is
    preferred.
    """

    node_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nodeId"),
        pydantic.Field(
            alias="nodeId",
            description="The preferred identifier for a device;\nsupply this value wherever {deviceId} is indicated in the endpoint.",
        ),
    ] = None
    """
    The preferred identifier for a device;
    supply this value wherever {deviceId} is indicated in the endpoint.
    """

    user: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user who registered the node. For untagged nodes,
     this user is the device owner.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The MagicDNS name of the device.
    Learn more about MagicDNS at https://tailscale.com/kb/1081/.
    """

    hostname: typing.Optional[str] = pydantic.Field(default=None)
    """
    The machine name in the admin console.
    Learn more about machine names at https://tailscale.com/kb/1098/.
    """

    client_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientVersion"),
        pydantic.Field(
            alias="clientVersion",
            description="The version of the Tailscale client\nsoftware; this is empty for external devices.",
        ),
    ] = None
    """
    The version of the Tailscale client
    software; this is empty for external devices.
    """

    update_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="updateAvailable"),
        pydantic.Field(
            alias="updateAvailable",
            description="'true' if a Tailscale client version\nupgrade is available. This value is empty for external devices.",
        ),
    ] = None
    """
    'true' if a Tailscale client version
    upgrade is available. This value is empty for external devices.
    """

    os: typing.Optional[str] = pydantic.Field(default=None)
    """
    The operating system that the device is running.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date on which the device was added
    to the tailnet; this is empty for external devices.
    """

    connected_to_control: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="connectedToControl"),
        pydantic.Field(
            alias="connectedToControl",
            description="Indicates if the device recently maintained a TCP connection to the Tailscale control server.",
        ),
    ] = None
    """
    Indicates if the device recently maintained a TCP connection to the Tailscale control server.
    """

    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSeen"),
        pydantic.Field(
            alias="lastSeen",
            description="When the device was last connected to the Tailscale control server. Omitted if the device has never been online or `connectedToControl` is true.",
        ),
    ] = None
    """
    When the device was last connected to the Tailscale control server. Omitted if the device has never been online or `connectedToControl` is true.
    """

    key_expiry_disabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="keyExpiryDisabled"),
        pydantic.Field(
            alias="keyExpiryDisabled",
            description="'true' if the keys for the device will not expire.\nLearn more at https://tailscale.com/kb/1028/.",
        ),
    ] = None
    """
    'true' if the keys for the device will not expire.
    Learn more at https://tailscale.com/kb/1028/.
    """

    expires: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The expiration date of the device's auth key.
    Learn more about key expiry at https://tailscale.com/kb/1028/.
    """

    authorized: typing.Optional[bool] = pydantic.Field(default=None)
    """
    'true' if the device has been authorized to join the tailnet; otherwise, 'false'.
    Learn more about device authorization at https://tailscale.com/kb/1099/.
    """

    is_external: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isExternal"),
        pydantic.Field(
            alias="isExternal",
            description="'true', indicates that a device is not a member of the tailnet, but is shared in to the tailnet;\nif 'false', the device is a member of the tailnet.\nLearn more about node sharing at https://tailscale.com/kb/1084/.",
        ),
    ] = None
    """
    'true', indicates that a device is not a member of the tailnet, but is shared in to the tailnet;
    if 'false', the device is a member of the tailnet.
    Learn more about node sharing at https://tailscale.com/kb/1084/.
    """

    multiple_connections: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="multipleConnections"),
        pydantic.Field(
            alias="multipleConnections",
            description="'true', indicates that multiple devices are currently connected using the same node key, which is usually a sign of node state being copied between machines.\nIf only one device is connected using this node's key, the field is omitted.\nIf the number of live connections goes back to 0 or 1, this field is also omitted, meaning it's not sticky. In case an attacker steals node state from a legitimate node, they can mask their activities by not connecting concurrently with the legitimate node.",
        ),
    ] = None
    """
    'true', indicates that multiple devices are currently connected using the same node key, which is usually a sign of node state being copied between machines.
    If only one device is connected using this node's key, the field is omitted.
    If the number of live connections goes back to 0 or 1, this field is also omitted, meaning it's not sticky. In case an attacker steals node state from a legitimate node, they can mask their activities by not connecting concurrently with the legitimate node.
    """

    machine_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="machineKey"),
        pydantic.Field(
            alias="machineKey",
            description="For internal use and is not required for any API operations.\nThis value is empty for external devices.",
        ),
    ] = None
    """
    For internal use and is not required for any API operations.
    This value is empty for external devices.
    """

    node_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nodeKey"),
        pydantic.Field(
            alias="nodeKey",
            description="Mostly for internal use, required for select operations, such as adding a node to a locked tailnet.\nLearn about tailnet locks at https://tailscale.com/kb/1226/.",
        ),
    ] = None
    """
    Mostly for internal use, required for select operations, such as adding a node to a locked tailnet.
    Learn about tailnet locks at https://tailscale.com/kb/1226/.
    """

    blocks_incoming_connections: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="blocksIncomingConnections"),
        pydantic.Field(
            alias="blocksIncomingConnections",
            description="'true' if the device is not allowed to accept any connections over Tailscale, including pings.\nLearn more in the \"Allow incoming connections\" section of https://tailscale.com/kb/1072/.",
        ),
    ] = None
    """
    'true' if the device is not allowed to accept any connections over Tailscale, including pings.
    Learn more in the "Allow incoming connections" section of https://tailscale.com/kb/1072/.
    """

    enabled_routes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="enabledRoutes"),
        pydantic.Field(
            alias="enabledRoutes",
            description="The subnet routes for this device that have been approved by a tailnet admin.\nLearn more about subnet routes at https://tailscale.com/kb/1019/.",
        ),
    ] = None
    """
    The subnet routes for this device that have been approved by a tailnet admin.
    Learn more about subnet routes at https://tailscale.com/kb/1019/.
    """

    advertised_routes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="advertisedRoutes"),
        pydantic.Field(
            alias="advertisedRoutes",
            description="The subnets this device requests to expose.\nLearn more about subnet routes at https://tailscale.com/kb/1019/.",
        ),
    ] = None
    """
    The subnets this device requests to expose.
    Learn more about subnet routes at https://tailscale.com/kb/1019/.
    """

    client_connectivity: typing_extensions.Annotated[
        typing.Optional[DeviceClientConnectivity],
        FieldMetadata(alias="clientConnectivity"),
        pydantic.Field(
            alias="clientConnectivity",
            description="clientConnectivity provides a report on the device's current physical network conditions.",
        ),
    ] = None
    """
    clientConnectivity provides a report on the device's current physical network conditions.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Lets you assign an identity to a device that is separate from human users, and use it as part of an ACL to restrict access.
    Once a device is tagged, the tag is the owner of that device.
    A single node can have multiple tags assigned.
    This value is empty for external devices.
    Learn more about tags at https://tailscale.com/kb/1068/.
    """

    tailnet_lock_error: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tailnetLockError"),
        pydantic.Field(
            alias="tailnetLockError",
            description="Indicates an issue with the tailnet lock node-key signature on this device.\nThis field is only populated when tailnet lock is enabled.",
        ),
    ] = None
    """
    Indicates an issue with the tailnet lock node-key signature on this device.
    This field is only populated when tailnet lock is enabled.
    """

    tailnet_lock_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tailnetLockKey"),
        pydantic.Field(
            alias="tailnetLockKey",
            description="The node's tailnet lock key.\nEvery node generates a tailnet lock key (so the value will be present) even if tailnet lock is not enabled.\nLearn more about tailnet lock at https://tailscale.com/kb/1226/.",
        ),
    ] = None
    """
    The node's tailnet lock key.
    Every node generates a tailnet lock key (so the value will be present) even if tailnet lock is not enabled.
    Learn more about tailnet lock at https://tailscale.com/kb/1226/.
    """

    ssh_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sshEnabled"),
        pydantic.Field(
            alias="sshEnabled",
            description="'true' if Tailscale SSH is enabled on this device.\nLearn more about Tailscale SSH at https://tailscale.com/kb/1193/.",
        ),
    ] = None
    """
    'true' if Tailscale SSH is enabled on this device.
    Learn more about Tailscale SSH at https://tailscale.com/kb/1193/.
    """

    posture_identity: typing_extensions.Annotated[
        typing.Optional[DevicePostureIdentity],
        FieldMetadata(alias="postureIdentity"),
        pydantic.Field(
            alias="postureIdentity",
            description='Contains extra identifiers from the device when the tailnet it is connected to has device posture identification collection enabled.\nIf the device has not opted-in to posture identification collection, this will contain {"disabled": true}.\nLearn more about posture identity at https://tailscale.com/kb/1326/device-identity.',
        ),
    ] = None
    """
    Contains extra identifiers from the device when the tailnet it is connected to has device posture identification collection enabled.
    If the device has not opted-in to posture identification collection, this will contain {"disabled": true}.
    Learn more about posture identity at https://tailscale.com/kb/1326/device-identity.
    """

    is_ephemeral: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isEphemeral"),
        pydantic.Field(
            alias="isEphemeral",
            description="'true' if the device is ephemeral.\nLearn more about ephemeral nodes at https://tailscale.com/kb/1111/ephemeral-nodes.",
        ),
    ] = None
    """
    'true' if the device is ephemeral.
    Learn more about ephemeral nodes at https://tailscale.com/kb/1111/ephemeral-nodes.
    """

    distro: typing.Optional[DeviceDistro] = pydantic.Field(default=None)
    """
    distro provides details of the operating system distribution, if available.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
