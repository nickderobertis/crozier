

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ssh_host_params_request_blocks import SshHostParamsRequestBlocks
from .ssh_key_request import SshKeyRequest
from .ssh_proxy_params_request import SshProxyParamsRequest


class SshHostParamsRequest(UniversalBaseModel):
    hostname: str = pydantic.Field()
    """
    The IP address or domain to connect to
    """

    port: typing.Optional[int] = pydantic.Field(default=None)
    """
    The SSH port to connect to for this host
    """

    user: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user to log in with for this host
    """

    identity_file: typing.Optional[str] = pydantic.Field(default=None)
    """
    The private key to use for this host
    """

    proxy_jump: typing.Optional[SshProxyParamsRequest] = pydantic.Field(default=None)
    """
    The SSH proxy configuration for this host
    """

    internal_ip: typing.Optional[str] = pydantic.Field(default=None)
    """
    The internal IP of the host used for communication inside the cluster. If not specified, `dstack` will use the IP address from `network` or from the first found internal network.
    """

    ssh_key: typing.Optional[SshKeyRequest] = None
    blocks: typing.Optional[SshHostParamsRequestBlocks] = pydantic.Field(default=None)
    """
    The amount of blocks to split the instance into, a number or `auto`. `auto` means as many as possible. The number of GPUs and CPUs must be divisible by the number of blocks. Defaults to the top-level `blocks` value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
