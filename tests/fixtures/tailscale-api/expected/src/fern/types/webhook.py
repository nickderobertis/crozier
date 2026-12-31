

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .webhook_provider_type import WebhookProviderType
from .webhook_subscriptions_item import WebhookSubscriptionsItem


class Webhook(UniversalBaseModel):
    endpoint_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endpointId"),
        pydantic.Field(alias="endpointId", description="ID of the webhook endpoint."),
    ] = None
    """
    ID of the webhook endpoint.
    """

    endpoint_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endpointUrl"),
        pydantic.Field(
            alias="endpointUrl", description="The endpoint that events are sent to from Tailscale via POST requests."
        ),
    ] = None
    """
    The endpoint that events are sent to from Tailscale via POST requests.
    """

    provider_type: typing_extensions.Annotated[
        typing.Optional[WebhookProviderType],
        FieldMetadata(alias="providerType"),
        pydantic.Field(
            alias="providerType",
            description="The provider type for the webhook destination, or an empty string if none are applicable.\nOutgoing webhook events are sent in the format expected by the provider type if non-empty.",
        ),
    ] = None
    """
    The provider type for the webhook destination, or an empty string if none are applicable.
    Outgoing webhook events are sent in the format expected by the provider type if non-empty.
    """

    creator_login_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="creatorLoginName"),
        pydantic.Field(
            alias="creatorLoginName",
            description="The login name for the creator of the webhook endpoint.\nIn some cases, such as webhooks created with an OAuth client, this can be blank.",
        ),
    ] = None
    """
    The login name for the creator of the webhook endpoint.
    In some cases, such as webhooks created with an OAuth client, this can be blank.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time the webhook endpoint was created.
    """

    last_modified: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastModified"),
        pydantic.Field(alias="lastModified", description="The time the webhook endpoint was last modified."),
    ] = None
    """
    The time the webhook endpoint was last modified.
    """

    subscriptions: typing.Optional[typing.List[WebhookSubscriptionsItem]] = pydantic.Field(default=None)
    """
    The list of subscribed events that trigger POST requests to the configured endpoint URL.
    Learn more about [webhook events](/kb/1213/webhooks#events).
    """

    secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    The webhook secret associated with the endpoint.
    Only populated on creation or when the secret is rotated.
    
    This secret is used for generating the `Tailscale-Webhook-Signature` header in requests sent to the endpoint URL.
    Learn more about [verifying webhook event signatures](/kb/1213/webhooks#verifying-an-event-signature).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
