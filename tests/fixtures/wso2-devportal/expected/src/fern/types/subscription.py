

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .api_info import ApiInfo
from .application_info import ApplicationInfo
from .subscription_status import SubscriptionStatus


class Subscription(UniversalBaseModel):
    subscription_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subscriptionId"),
        pydantic.Field(alias="subscriptionId", description="The UUID of the subscription"),
    ] = None
    """
    The UUID of the subscription
    """

    application_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="applicationId"),
        pydantic.Field(alias="applicationId", description="The UUID of the application"),
    ]
    """
    The UUID of the application
    """

    api_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiId"),
        pydantic.Field(alias="apiId", description="The unique identifier of the API."),
    ] = None
    """
    The unique identifier of the API.
    """

    api_info: typing_extensions.Annotated[
        typing.Optional[ApiInfo], FieldMetadata(alias="apiInfo"), pydantic.Field(alias="apiInfo")
    ] = None
    application_info: typing_extensions.Annotated[
        typing.Optional[ApplicationInfo],
        FieldMetadata(alias="applicationInfo"),
        pydantic.Field(alias="applicationInfo"),
    ] = None
    throttling_policy: typing_extensions.Annotated[
        str, FieldMetadata(alias="throttlingPolicy"), pydantic.Field(alias="throttlingPolicy")
    ]
    requested_throttling_policy: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="requestedThrottlingPolicy"),
        pydantic.Field(alias="requestedThrottlingPolicy"),
    ] = None
    status: typing.Optional[SubscriptionStatus] = None
    redirection_params: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="redirectionParams"),
        pydantic.Field(
            alias="redirectionParams", description="A url and other parameters the subscriber can be redirected."
        ),
    ] = None
    """
    A url and other parameters the subscriber can be redirected.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
