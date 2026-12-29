

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ssh_key_request import SshKeyRequest


class SshProxyParamsRequest(UniversalBaseModel):
    hostname: str = pydantic.Field()
    """
    The IP address or domain of proxy host
    """

    port: typing.Optional[int] = pydantic.Field(default=None)
    """
    The SSH port of proxy host
    """

    user: str = pydantic.Field()
    """
    The user to log in with for proxy host
    """

    identity_file: str = pydantic.Field()
    """
    The private key to use for proxy host
    """

    ssh_key: typing.Optional[SshKeyRequest] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
