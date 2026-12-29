

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ssh_key_request import SshKeyRequest
from .ssh_params_request_hosts_item import SshParamsRequestHostsItem
from .ssh_proxy_params_request import SshProxyParamsRequest


class SshParamsRequest(UniversalBaseModel):
    user: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user to log in with on all hosts
    """

    port: typing.Optional[int] = pydantic.Field(default=None)
    """
    The SSH port to connect to
    """

    identity_file: typing.Optional[str] = pydantic.Field(default=None)
    """
    The private key to use for all hosts
    """

    ssh_key: typing.Optional[SshKeyRequest] = None
    proxy_jump: typing.Optional[SshProxyParamsRequest] = pydantic.Field(default=None)
    """
    The SSH proxy configuration for all hosts
    """

    hosts: typing.List[SshParamsRequestHostsItem] = pydantic.Field()
    """
    The per host connection parameters: a hostname or an object that overrides default ssh parameters
    """

    network: typing.Optional[str] = pydantic.Field(default=None)
    """
    The network address for cluster setup in the format `<ip>/<netmask>`. `dstack` will use IP addresses from this network for communication between hosts. If not specified, `dstack` will use IPs from the first found internal network.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
