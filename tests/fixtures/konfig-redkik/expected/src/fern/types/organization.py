

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .organization_additional_fields_item import OrganizationAdditionalFieldsItem
from .organization_allowed_address_types_item import OrganizationAllowedAddressTypesItem
from .organization_cost_breakdown import OrganizationCostBreakdown
from .organization_policy import OrganizationPolicy


class Organization(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: str
    allowed_immediate_payment_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="allowedImmediatePaymentTypes"),
        pydantic.Field(
            alias="allowedImmediatePaymentTypes",
            description="A list of payment types that allow immediate booking creation when usually they would be pending",
        ),
    ] = None
    """
    A list of payment types that allow immediate booking creation when usually they would be pending
    """

    allow_pay_invoice: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowPayInvoice"),
        pydantic.Field(alias="allowPayInvoice", description="Allow payment to be taken later by invoice"),
    ] = None
    """
    Allow payment to be taken later by invoice
    """

    allow_pay_card: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowPayCard"),
        pydantic.Field(alias="allowPayCard", description="Allow payment to be taken by credit card"),
    ] = None
    """
    Allow payment to be taken by credit card
    """

    allow_confirmation_pay_invoice: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowConfirmationPayInvoice"),
        pydantic.Field(
            alias="allowConfirmationPayInvoice",
            description="Allow payment to be taken later by invoice on confirmation flow",
        ),
    ] = None
    """
    Allow payment to be taken later by invoice on confirmation flow
    """

    allow_confirmation_pay_card: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowConfirmationPayCard"),
        pydantic.Field(
            alias="allowConfirmationPayCard",
            description="Allow payment to be taken by credit card on confirmation flow",
        ),
    ] = None
    """
    Allow payment to be taken by credit card on confirmation flow
    """

    allow_consignee: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowConsignee"),
        pydantic.Field(alias="allowConsignee", description="Allow consignees to be added during quotation"),
    ] = None
    """
    Allow consignees to be added during quotation
    """

    allow_user_claim: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowUserClaim"),
        pydantic.Field(alias="allowUserClaim", description="Allow users to access claim form"),
    ] = None
    """
    Allow users to access claim form
    """

    allow_letter_of_credit: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowLetterOfCredit"),
        pydantic.Field(
            alias="allowLetterOfCredit", description="Allow letter of credit information to be added during quotation"
        ),
    ] = None
    """
    Allow letter of credit information to be added during quotation
    """

    allow_policy_modify_tech_fee: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowPolicyModifyTechFee"),
        pydantic.Field(
            alias="allowPolicyModifyTechFee", description="Allow an organizations policy to alter the tech fee"
        ),
    ] = None
    """
    Allow an organizations policy to alter the tech fee
    """

    parent: typing.Optional["Organization"] = None
    address_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="addressId"), pydantic.Field(alias="addressId")
    ] = None
    address: typing.Optional[typing.Dict[str, typing.Any]] = None
    policies: typing.List[OrganizationPolicy]
    external_reference: typing_extensions.Annotated[
        str, FieldMetadata(alias="externalReference"), pydantic.Field(alias="externalReference")
    ]
    reference_prefix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="referencePrefix"), pydantic.Field(alias="referencePrefix")
    ] = None
    stripe_account_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stripeAccountId"), pydantic.Field(alias="stripeAccountId")
    ] = None
    type: float
    created_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    deleted_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deletedAt"), pydantic.Field(alias="deletedAt")
    ] = None
    invoice_customer_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="invoiceCustomerId"),
        pydantic.Field(alias="invoiceCustomerId", description="Invoice customer id"),
    ] = None
    """
    Invoice customer id
    """

    require_notification: typing_extensions.Annotated[
        bool, FieldMetadata(alias="requireNotification"), pydantic.Field(alias="requireNotification")
    ]
    notification_method: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="notificationMethod"),
        pydantic.Field(alias="notificationMethod", description="Notification method, 0 for nothing, 1 for email"),
    ]
    """
    Notification method, 0 for nothing, 1 for email
    """

    notification_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="notificationEmail"), pydantic.Field(alias="notificationEmail")
    ] = None
    billing_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="billingAddress"), pydantic.Field(alias="billingAddress")
    ] = None
    billing_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="billingEmail"), pydantic.Field(alias="billingEmail")
    ] = None
    allow_confirm: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowConfirm"), pydantic.Field(alias="allowConfirm")
    ]
    allow_referrals: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowReferrals"), pydantic.Field(alias="allowReferrals")
    ]
    allow_refer_accepted: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowReferAccepted"),
        pydantic.Field(alias="allowReferAccepted", description="Allow referring of accepted offers"),
    ] = None
    """
    Allow referring of accepted offers
    """

    allow_quotation: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowQuotation"), pydantic.Field(alias="allowQuotation")
    ]
    allow_claims: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowClaims"), pydantic.Field(alias="allowClaims")
    ]
    claim_template_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="claimTemplateId"),
        pydantic.Field(alias="claimTemplateId", description="UUID of email template used for sending claim by email"),
    ] = None
    """
    UUID of email template used for sending claim by email
    """

    claim_email: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="claimEmail"),
        pydantic.Field(alias="claimEmail", description="Email address of claim recipient, give in policy instead"),
    ] = None
    """
    Email address of claim recipient, give in policy instead
    """

    allow_modify_booking_fee: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowModifyBookingFee"), pydantic.Field(alias="allowModifyBookingFee")
    ]
    allow_beneficiary: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowBeneficiary"), pydantic.Field(alias="allowBeneficiary")
    ]
    allow_multi_commodity: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowMultiCommodity"), pydantic.Field(alias="allowMultiCommodity")
    ]
    public_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicUrl"), pydantic.Field(alias="publicUrl")
    ] = None
    public_date_format: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicDateFormat"), pydantic.Field(alias="publicDateFormat")
    ] = None
    public_locale: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicLocale"), pydantic.Field(alias="publicLocale")
    ] = None
    tax_ruleset_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="taxRulesetId"),
        pydantic.Field(alias="taxRulesetId", description="The ruleset of taxes applied to this organization"),
    ] = None
    """
    The ruleset of taxes applied to this organization
    """

    hide_costs: typing_extensions.Annotated[bool, FieldMetadata(alias="hideCosts"), pydantic.Field(alias="hideCosts")]
    cost_breakdown: typing_extensions.Annotated[
        OrganizationCostBreakdown,
        FieldMetadata(alias="costBreakdown"),
        pydantic.Field(alias="costBreakdown", description="Hide the cost breakdown in the customer & TI views"),
    ]
    """
    Hide the cost breakdown in the customer & TI views
    """

    hide_zero_values: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hideZeroValues"),
        pydantic.Field(alias="hideZeroValues", description="Hides zero values"),
    ] = None
    """
    Hides zero values
    """

    require_confirmation: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="requireConfirmation"),
        pydantic.Field(
            alias="requireConfirmation",
            description="Dictates should the end customer be directed to the confirmation flow",
        ),
    ]
    """
    Dictates should the end customer be directed to the confirmation flow
    """

    allowed_address_types: typing_extensions.Annotated[
        typing.Optional[typing.List[OrganizationAllowedAddressTypesItem]],
        FieldMetadata(alias="allowedAddressTypes"),
        pydantic.Field(
            alias="allowedAddressTypes", description="A list of address types shown in client/public portal"
        ),
    ] = None
    """
    A list of address types shown in client/public portal
    """

    contact_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contactEmail"), pydantic.Field(alias="contactEmail")
    ] = None
    additional_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[OrganizationAdditionalFieldsItem]],
        FieldMetadata(alias="additionalFields"),
        pydantic.Field(alias="additionalFields"),
    ] = None
    enforce_tracking_code: typing_extensions.Annotated[
        bool, FieldMetadata(alias="enforceTrackingCode"), pydantic.Field(alias="enforceTrackingCode")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Organization)
