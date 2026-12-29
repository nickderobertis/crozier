

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .custom_attribute import CustomAttribute
from .throttle_limit import ThrottleLimit
from .throttle_policy import ThrottlePolicy


class SubscriptionThrottlePolicy(ThrottlePolicy):
    billing_plan: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="billingPlan"), pydantic.Field(alias="billingPlan")
    ] = None
    custom_attributes: typing_extensions.Annotated[
        typing.Optional[typing.List[CustomAttribute]],
        FieldMetadata(alias="customAttributes"),
        pydantic.Field(
            alias="customAttributes", description="Custom attributes added to the Subscription Throttle policy"
        ),
    ] = None
    """
    Custom attributes added to the Subscription Throttle policy
    """

    default_limit: typing_extensions.Annotated[
        ThrottleLimit, FieldMetadata(alias="defaultLimit"), pydantic.Field(alias="defaultLimit")
    ]
    rate_limit_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="rateLimitCount"), pydantic.Field(alias="rateLimitCount")
    ] = None
    rate_limit_time_unit: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rateLimitTimeUnit"), pydantic.Field(alias="rateLimitTimeUnit")
    ] = None
    stop_on_quota_reach: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="stopOnQuotaReach"), pydantic.Field(alias="stopOnQuotaReach")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
