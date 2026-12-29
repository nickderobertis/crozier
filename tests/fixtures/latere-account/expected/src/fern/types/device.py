

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device_folders_item import DeviceFoldersItem
from .device_isolation import DeviceIsolation
from .device_network import DeviceNetwork
from .device_status import DeviceStatus


class Device(UniversalBaseModel):
    """
    One of the person's computers, connected as an environment the sessions they start work on.
    """

    arch: typing.Optional[str] = pydantic.Field(default=None)
    """
    Its architecture, such as `arm64` or `amd64`.
    """

    created_at: dt.datetime
    folders: typing.List[DeviceFoldersItem] = pydantic.Field()
    """
    The folders the computer lets a session work in, read-only unless `write` is true. Empty until it has connected.
    """

    id: str = pydantic.Field()
    """
    The computer's id, which is also its environment's name in Environments.
    """

    isolation: DeviceIsolation = pydantic.Field()
    """
    How a session's commands are confined on the computer: `process`, the operating system's sandbox, which keeps them to the granted folders.
    """

    last_seen: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the computer was last heard from.
    """

    name: str = pydantic.Field()
    """
    What the person calls it.
    """

    network: typing.Optional[DeviceNetwork] = pydantic.Field(default=None)
    """
    The network the computer allows a session: `none`; `allowlist` and the hosts it names; or `open`, any public host but those `blocked` names, where `hosts` are the ports beyond 443 and 80 it admits, each as `host:port`. Under `open`, anything a session can read in the computer's folders can be sent to any public host.
    """

    online: bool
    os: typing.Optional[str] = pydantic.Field(default=None)
    """
    The operating system the computer reports while it is connected, such as `darwin` or `linux`. Absent until it has connected.
    """

    status: DeviceStatus = pydantic.Field()
    """
    `online` while the computer serves its environment, `offline` while it does not, and `unknown` when its state could not be read.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
