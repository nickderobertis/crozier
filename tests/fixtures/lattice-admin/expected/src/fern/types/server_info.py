

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .server_info_state import ServerInfoState


class ServerInfo(UniversalBaseModel):
    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Lattice version
    """

    state: typing.Optional[ServerInfoState] = pydantic.Field(default=None)
    """
    Server state
    """

    uptime_sec: typing.Optional[int] = pydantic.Field(default=None)
    """
    Server uptime in seconds
    """

    node_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Node identifier
    """

    cluster: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cluster name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
