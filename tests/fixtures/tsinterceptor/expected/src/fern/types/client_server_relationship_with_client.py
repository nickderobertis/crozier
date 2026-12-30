

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .client import Client
from .client_server_data import ClientServerData


class ClientServerRelationshipWithClient(ClientServerData):
    client: typing.Optional[Client] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
