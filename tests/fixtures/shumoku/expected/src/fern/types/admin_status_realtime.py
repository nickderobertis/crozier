

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminStatusRealtime(UniversalBaseModel):
    web_socket_clients: typing_extensions.Annotated[
        int, FieldMetadata(alias="webSocketClients"), pydantic.Field(alias="webSocketClients")
    ]
    sse_subscribers: typing_extensions.Annotated[
        int, FieldMetadata(alias="sseSubscribers"), pydantic.Field(alias="sseSubscribers")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
