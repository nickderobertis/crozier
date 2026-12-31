

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .billing_summary_add_ons_item import BillingSummaryAddOnsItem
from .billing_summary_interval import BillingSummaryInterval
from .billing_summary_plan import BillingSummaryPlan
from .billing_summary_product_key import BillingSummaryProductKey
from .billing_summary_publication_status import BillingSummaryPublicationStatus
from .credit_wallet import CreditWallet


class BillingSummary(UniversalBaseModel):
    plan: typing.Optional[BillingSummaryPlan] = None
    product_key: typing_extensions.Annotated[
        typing.Optional[BillingSummaryProductKey], FieldMetadata(alias="productKey"), pydantic.Field(alias="productKey")
    ] = None
    active_product_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="activeProductKeys"),
        pydantic.Field(alias="activeProductKeys"),
    ] = None
    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Subscription status (e.g. ACTIVE, TRIALING, INACTIVE).
    """

    interval: typing.Optional[BillingSummaryInterval] = None
    current_period_end: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="currentPeriodEnd"), pydantic.Field(alias="currentPeriodEnd")
    ] = None
    cancel_at_period_end: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="cancelAtPeriodEnd"), pydantic.Field(alias="cancelAtPeriodEnd")
    ] = None
    grace_ends_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="graceEndsAt"), pydantic.Field(alias="graceEndsAt")
    ] = None
    can_publish: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canPublish"),
        pydantic.Field(
            alias="canPublish",
            description="Portfolio-publish entitlement is a separate system from the AI credit wallet below.",
        ),
    ] = None
    """
    Portfolio-publish entitlement is a separate system from the AI credit wallet below.
    """

    eligible_for_trial: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="eligibleForTrial"), pydantic.Field(alias="eligibleForTrial")
    ] = None
    access_ends_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="accessEndsAt"), pydantic.Field(alias="accessEndsAt")
    ] = None
    publication_status: typing_extensions.Annotated[
        typing.Optional[BillingSummaryPublicationStatus],
        FieldMetadata(alias="publicationStatus"),
        pydantic.Field(alias="publicationStatus"),
    ] = None
    entitlements: typing.Optional[typing.List[str]] = None
    credits: typing.Optional[CreditWallet] = None
    catalog: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Public product/pricing catalog (prices, intervals, entitlements per plan).
    """

    credit_economics: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="creditEconomics"),
        pydantic.Field(alias="creditEconomics"),
    ] = None
    add_ons: typing_extensions.Annotated[
        typing.Optional[typing.List[BillingSummaryAddOnsItem]],
        FieldMetadata(alias="addOns"),
        pydantic.Field(alias="addOns"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
