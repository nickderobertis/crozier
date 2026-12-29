

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NetworkConfig(UniversalBaseModel):
    """
    Definition of the way how to prepare VPN networks.
    """

    ip: str = pydantic.Field()
    """
    IP address of the network. May contain netmask, e.g. `192.168.0.0/16`.
    """

    mask: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional netmask (only if not provided within the `ip` argument).
    """

    gateway: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional gateway address for the network.
    """

    add_requestor: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If True, adds requestor with ip `requestor_ip` to the network.
    """

    requestor_ip: typing.Optional[str] = pydantic.Field(default=None)
    """
    Ip of the requestor node in the network. Ignored if not `add_requestor`. If `None`, next free ip will be assigned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
