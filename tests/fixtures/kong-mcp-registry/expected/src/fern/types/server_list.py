

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .server_list_metadata import ServerListMetadata
from .server_response import ServerResponse


class ServerList(UniversalBaseModel):
    servers: typing.List[ServerResponse]
    metadata: typing.Optional[ServerListMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
