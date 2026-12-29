

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WebhookResource(UniversalBaseModel):
    """
    WebhookResource describes a resource and a list of supported events, once event is triggered CallFire performs an HTTP POST request to a client's endpoint
    """

    resource: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name of a webhook resource (ex: InboundCall, OutboundCall, InboundText, OutboundText, CallBroadcast, TextBroadcast, etc...)
    """

    supported_events: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="supportedEvents"),
        pydantic.Field(
            alias="supportedEvents",
            description="A list of event names which are supported by webhook resource (ex: Started, Stopped, Finished, etc.)",
        ),
    ] = None
    """
    A list of event names which are supported by webhook resource (ex: Started, Stopped, Finished, etc.)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
