

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WebsockNotifConfig(UniversalBaseModel):
    websocket_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="websocketUri"),
        pydantic.Field(
            alias="websocketUri",
            description="Set by AMS to indicate to the service consumer the Websocket URI to be used for delivering notifications.",
        ),
    ] = None
    """
    Set by AMS to indicate to the service consumer the Websocket URI to be used for delivering notifications.
    """

    request_websocket_uri: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="requestWebsocketUri"),
        pydantic.Field(
            alias="requestWebsocketUri",
            description="Set to true by the service consumer to indicate that Websocket delivery is requested.",
        ),
    ] = None
    """
    Set to true by the service consumer to indicate that Websocket delivery is requested.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
