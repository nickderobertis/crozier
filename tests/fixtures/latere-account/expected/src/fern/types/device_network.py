

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device_network_mode import DeviceNetworkMode


class DeviceNetwork(UniversalBaseModel):
    """
    The network the computer allows a session: `none`; `allowlist` and the hosts it names; or `open`, any public host but those `blocked` names, where `hosts` are the ports beyond 443 and 80 it admits, each as `host:port`. Under `open`, anything a session can read in the computer's folders can be sent to any public host.
    """

    blocked: typing.List[str] = pydantic.Field()
    """
    The hosts a computer on `open` blocks: a host, an address, or `*.example.com` for the names below it, alone or as `host:port`. Empty under the other modes.
    """

    hosts: typing.List[str]
    mode: DeviceNetworkMode

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
