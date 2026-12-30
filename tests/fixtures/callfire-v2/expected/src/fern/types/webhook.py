

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Webhook(UniversalBaseModel):
    """
    Webhook is a user-defined callback, which can be maintained via API. CallFire will send POST request to a client's endpoint defined in webhook once one of assigned events is triggered. See [webhooks guide](https://developers.callfire.com/webhooks-guide.html) for more information about CallFire Webhooks API.
    """

    callback: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL that webhook will send POST to on resource event trigger
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(
            alias="createdAt",
            description="A time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000",
        ),
    ] = None
    """
    A time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)
    """

    events: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Comma separated list of events on resource that will trigger callbacks (ex: STARTED, STOPPED, FINISHED, etc...). 
    """

    expires_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt", description="~")
    ] = None
    """
    ~
    """

    fields: typing.Optional[str] = pydantic.Field(default=None)
    """
    A limit callback response to a particular fields
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of a webhook
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name of a webhook
    """

    non_strict_ssl: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="nonStrictSsl"),
        pydantic.Field(
            alias="nonStrictSsl",
            description="A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)",
        ),
    ] = None
    """
    A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)
    """

    resource: typing.Optional[str] = pydantic.Field(default=None)
    """
    A resource name that webhook is watching events on. Use GET /webhooks/resources to determine resources and events available (ex: InboundCall, OutboundCall, InboundText, OutboundText, CallBroadcast, TextBroadcast, etc...)
    """

    secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    Webhook secret token which is used as a signing key to HmacSHA1 hash of json payload which is returned in 'X-CallFire-Signature' header. This header can be used to verify callback POST is coming from CallFire. See [security guide](https://developers.callfire.com/security-guide.html)
    """

    single_use: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="singleUse"),
        pydantic.Field(
            alias="singleUse",
            description="If true is set then webhook triggers only once. Afterwards the webhook will be deleted",
        ),
    ] = None
    """
    If true is set then webhook triggers only once. Afterwards the webhook will be deleted
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(
            alias="updatedAt",
            description="A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000",
        ),
    ] = None
    """
    A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
