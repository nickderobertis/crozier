

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .account_brand import AccountBrand
from .account_country import AccountCountry
from .account_country_or_default import AccountCountryOrDefault
from .account_entity_type import AccountEntityType
from .account_industry import AccountIndustry
from .account_receiver_period_time_unit import AccountReceiverPeriodTimeUnit
from .account_status import AccountStatus
from .account_trust_level import AccountTrustLevel
from .date_time_zone import DateTimeZone
from .duration import Duration
from .local_time_zone_restriction import LocalTimeZoneRestriction
from .locale import Locale
from .time_zone import TimeZone
from .zone_id import ZoneId


class Account(UniversalBaseModel):
    """
    Object represents user account in Callfire system
    """

    active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    age: typing.Optional[Duration] = None
    agency_managed_accounts: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="agencyManagedAccounts"),
        pydantic.Field(alias="agencyManagedAccounts", description="~"),
    ] = None
    """
    ~
    """

    allowed_to_create_campaign: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowedToCreateCampaign"),
        pydantic.Field(alias="allowedToCreateCampaign", description="~"),
    ] = None
    """
    ~
    """

    api_call_limit: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="apiCallLimit"), pydantic.Field(alias="apiCallLimit", description="~")
    ] = None
    """
    ~
    """

    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    auto_add_do_not_contact: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoAddDoNotContact"),
        pydantic.Field(alias="autoAddDoNotContact", description="~"),
    ] = None
    """
    ~
    """

    brand: typing.Optional[AccountBrand] = pydantic.Field(default=None)
    """
    ~
    """

    canceled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    canceled_or_archived: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canceledOrArchived"),
        pydantic.Field(alias="canceledOrArchived", description="~"),
    ] = None
    """
    ~
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    company_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="companyName"), pydantic.Field(alias="companyName", description="~")
    ] = None
    """
    ~
    """

    country: typing.Optional[AccountCountry] = pydantic.Field(default=None)
    """
    ~
    """

    country_or_default: typing_extensions.Annotated[
        typing.Optional[AccountCountryOrDefault],
        FieldMetadata(alias="countryOrDefault"),
        pydantic.Field(alias="countryOrDefault", description="~"),
    ] = None
    """
    ~
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ~
    """

    date_time_zone: typing_extensions.Annotated[
        typing.Optional[DateTimeZone], FieldMetadata(alias="dateTimeZone"), pydantic.Field(alias="dateTimeZone")
    ] = None
    default_notification_ttl_millis: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="defaultNotificationTtlMillis"),
        pydantic.Field(alias="defaultNotificationTtlMillis", description="~"),
    ] = None
    """
    ~
    """

    default_number_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="defaultNumberId"),
        pydantic.Field(alias="defaultNumberId", description="~"),
    ] = None
    """
    ~
    """

    ein: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    entity_type: typing_extensions.Annotated[
        typing.Optional[AccountEntityType],
        FieldMetadata(alias="entityType"),
        pydantic.Field(alias="entityType", description="~"),
    ] = None
    """
    ~
    """

    ez: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    failed_verification_attempts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="failedVerificationAttempts"),
        pydantic.Field(alias="failedVerificationAttempts", description="~"),
    ] = None
    """
    ~
    """

    from_number_pool: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fromNumberPool"),
        pydantic.Field(alias="fromNumberPool", description="~"),
    ] = None
    """
    ~
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of an account
    """

    industry: typing.Optional[AccountIndustry] = pydantic.Field(default=None)
    """
    ~
    """

    industry_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="industryName"), pydantic.Field(alias="industryName", description="~")
    ] = None
    """
    ~
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    local_time_zone_restriction: typing_extensions.Annotated[
        typing.Optional[LocalTimeZoneRestriction],
        FieldMetadata(alias="localTimeZoneRestriction"),
        pydantic.Field(alias="localTimeZoneRestriction"),
    ] = None
    locale: typing.Optional[Locale] = None
    max_agents: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxAgents"), pydantic.Field(alias="maxAgents", description="~")
    ] = None
    """
    ~
    """

    message_class: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="messageClass"), pydantic.Field(alias="messageClass", description="~")
    ] = None
    """
    ~
    """

    message_flows: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="messageFlows"),
        pydantic.Field(alias="messageFlows", description="~"),
    ] = None
    """
    ~
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name associated with an account
    """

    outbound_threshold: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="outboundThreshold"),
        pydantic.Field(alias="outboundThreshold", description="~"),
    ] = None
    """
    ~
    """

    receiver_period_call: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="receiverPeriodCall"),
        pydantic.Field(alias="receiverPeriodCall", description="~"),
    ] = None
    """
    ~
    """

    receiver_period_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="receiverPeriodEnabled"),
        pydantic.Field(alias="receiverPeriodEnabled", description="~"),
    ] = None
    """
    ~
    """

    receiver_period_global: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="receiverPeriodGlobal"),
        pydantic.Field(alias="receiverPeriodGlobal", description="~"),
    ] = None
    """
    ~
    """

    receiver_period_text: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="receiverPeriodText"),
        pydantic.Field(alias="receiverPeriodText", description="~"),
    ] = None
    """
    ~
    """

    receiver_period_time_unit: typing_extensions.Annotated[
        typing.Optional[AccountReceiverPeriodTimeUnit],
        FieldMetadata(alias="receiverPeriodTimeUnit"),
        pydantic.Field(alias="receiverPeriodTimeUnit", description="~"),
    ] = None
    """
    ~
    """

    retain_only_metadata: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="retainOnlyMetadata"),
        pydantic.Field(alias="retainOnlyMetadata", description="~"),
    ] = None
    """
    ~
    """

    retain_only_metadata_last_detail_record_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="retainOnlyMetadataLastDetailRecordId"),
        pydantic.Field(alias="retainOnlyMetadataLastDetailRecordId", description="~"),
    ] = None
    """
    ~
    """

    retain_only_metadata_last_modified: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="retainOnlyMetadataLastModified"),
        pydantic.Field(alias="retainOnlyMetadataLastModified", description="~"),
    ] = None
    """
    ~
    """

    scrub: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    shared_short_code_allowed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sharedShortCodeAllowed"),
        pydantic.Field(alias="sharedShortCodeAllowed", description="~"),
    ] = None
    """
    ~
    """

    shared_short_code_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sharedShortCodeId"),
        pydantic.Field(alias="sharedShortCodeId", description="~"),
    ] = None
    """
    ~
    """

    soa_account: typing_extensions.Annotated[
        typing.Optional["Account"], FieldMetadata(alias="soaAccount"), pydantic.Field(alias="soaAccount")
    ] = None
    start_capable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="startCapable"),
        pydantic.Field(alias="startCapable", description="~"),
    ] = None
    """
    ~
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    status: typing.Optional[AccountStatus] = pydantic.Field(default=None)
    """
    ~
    """

    text_outbound_threshold: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="textOutboundThreshold"),
        pydantic.Field(alias="textOutboundThreshold", description="~"),
    ] = None
    """
    ~
    """

    time_zone: typing_extensions.Annotated[
        typing.Optional[TimeZone], FieldMetadata(alias="timeZone"), pydantic.Field(alias="timeZone")
    ] = None
    time_zone_id: typing_extensions.Annotated[
        typing.Optional[ZoneId], FieldMetadata(alias="timeZoneId"), pydantic.Field(alias="timeZoneId")
    ] = None
    trust_level: typing_extensions.Annotated[
        typing.Optional[AccountTrustLevel],
        FieldMetadata(alias="trustLevel"),
        pydantic.Field(alias="trustLevel", description="~"),
    ] = None
    """
    ~
    """

    tsr_agreement: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="tsrAgreement"),
        pydantic.Field(alias="tsrAgreement", description="~"),
    ] = None
    """
    ~
    """

    tsr_initials: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tsrInitials"), pydantic.Field(alias="tsrInitials", description="~")
    ] = None
    """
    ~
    """

    ui_context: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uiContext"), pydantic.Field(alias="uiContext", description="~")
    ] = None
    """
    ~
    """

    universal: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    website: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    zipcode: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Account)
