

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .monetization_info import MonetizationInfo
from .throttling_policy_permission_info import ThrottlingPolicyPermissionInfo
from .throttling_policy_policy_level import ThrottlingPolicyPolicyLevel
from .throttling_policy_quota_policy_type import ThrottlingPolicyQuotaPolicyType
from .throttling_policy_tier_plan import ThrottlingPolicyTierPlan


class ThrottlingPolicy(UniversalBaseModel):
    name: str
    description: typing.Optional[str] = None
    policy_level: typing_extensions.Annotated[
        typing.Optional[ThrottlingPolicyPolicyLevel],
        FieldMetadata(alias="policyLevel"),
        pydantic.Field(alias="policyLevel"),
    ] = None
    attributes: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Custom attributes added to the throttling policy
    """

    request_count: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="requestCount"),
        pydantic.Field(
            alias="requestCount", description="Maximum number of requests which can be sent within a provided unit time"
        ),
    ]
    """
    Maximum number of requests which can be sent within a provided unit time
    """

    data_unit: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dataUnit"),
        pydantic.Field(
            alias="dataUnit",
            description='Unit of data allowed to be transfered. Allowed values are "KB", "MB" and "GB"',
        ),
    ] = None
    """
    Unit of data allowed to be transfered. Allowed values are "KB", "MB" and "GB"
    """

    unit_time: typing_extensions.Annotated[int, FieldMetadata(alias="unitTime"), pydantic.Field(alias="unitTime")]
    time_unit: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="timeUnit"), pydantic.Field(alias="timeUnit")
    ] = None
    rate_limit_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rateLimitCount"),
        pydantic.Field(alias="rateLimitCount", description="Burst control request count"),
    ] = None
    """
    Burst control request count
    """

    rate_limit_time_unit: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rateLimitTimeUnit"),
        pydantic.Field(alias="rateLimitTimeUnit", description="Burst control time unit"),
    ] = None
    """
    Burst control time unit
    """

    quota_policy_type: typing_extensions.Annotated[
        typing.Optional[ThrottlingPolicyQuotaPolicyType],
        FieldMetadata(alias="quotaPolicyType"),
        pydantic.Field(alias="quotaPolicyType", description="Default quota limit type"),
    ] = None
    """
    Default quota limit type
    """

    tier_plan: typing_extensions.Annotated[
        ThrottlingPolicyTierPlan,
        FieldMetadata(alias="tierPlan"),
        pydantic.Field(
            alias="tierPlan",
            description="This attribute declares whether this tier is available under commercial or free",
        ),
    ]
    """
    This attribute declares whether this tier is available under commercial or free
    """

    stop_on_quota_reach: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="stopOnQuotaReach"),
        pydantic.Field(
            alias="stopOnQuotaReach",
            description="If this attribute is set to false, you are capabale of sending requests\neven if the request count exceeded within a unit time",
        ),
    ]
    """
    If this attribute is set to false, you are capabale of sending requests
    even if the request count exceeded within a unit time
    """

    monetization_attributes: typing_extensions.Annotated[
        typing.Optional[MonetizationInfo],
        FieldMetadata(alias="monetizationAttributes"),
        pydantic.Field(alias="monetizationAttributes"),
    ] = None
    throttling_policy_permissions: typing_extensions.Annotated[
        typing.Optional[ThrottlingPolicyPermissionInfo],
        FieldMetadata(alias="throttlingPolicyPermissions"),
        pydantic.Field(alias="throttlingPolicyPermissions"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
