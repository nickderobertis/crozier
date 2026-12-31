

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .organization_form_dto_additional_fields_item import OrganizationFormDtoAdditionalFieldsItem
from .organization_form_dto_allowed_address_types_item import OrganizationFormDtoAllowedAddressTypesItem
from .organization_form_dto_cost_breakdown import OrganizationFormDtoCostBreakdown
from .user import User


class OrganizationFormDto(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: str
    allow_quotation: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowQuotation"), pydantic.Field(alias="allowQuotation")
    ]
    allow_pay_card: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowPayCard"), pydantic.Field(alias="allowPayCard")
    ] = None
    allow_pay_invoice: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowPayInvoice"), pydantic.Field(alias="allowPayInvoice")
    ] = None
    allow_confirmation_pay_card: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowConfirmationPayCard"),
        pydantic.Field(alias="allowConfirmationPayCard"),
    ] = None
    allow_confirmation_pay_invoice: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowConfirmationPayInvoice"),
        pydantic.Field(alias="allowConfirmationPayInvoice"),
    ] = None
    allowed_immediate_payment_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="allowedImmediatePaymentTypes"),
        pydantic.Field(alias="allowedImmediatePaymentTypes"),
    ] = None
    allow_consignee: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowConsignee"), pydantic.Field(alias="allowConsignee")
    ] = None
    allow_letter_of_credit: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowLetterOfCredit"), pydantic.Field(alias="allowLetterOfCredit")
    ] = None
    allow_user_claim: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowUserClaim"), pydantic.Field(alias="allowUserClaim")
    ] = None
    allow_policy_modify_tech_fee: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowPolicyModifyTechFee"),
        pydantic.Field(alias="allowPolicyModifyTechFee"),
    ] = None
    type: float
    users: typing.Optional[typing.List[User]] = None
    parent_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentId"), pydantic.Field(alias="parentId")
    ] = None
    stripe_account_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stripeAccountId"), pydantic.Field(alias="stripeAccountId")
    ] = None
    external_reference: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="externalReference"), pydantic.Field(alias="externalReference")
    ] = None
    reference_prefix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="referencePrefix"), pydantic.Field(alias="referencePrefix")
    ] = None
    public_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicUrl"), pydantic.Field(alias="publicUrl")
    ] = None
    public_date_format: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicDateFormat"), pydantic.Field(alias="publicDateFormat")
    ] = None
    public_locale: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicLocale"), pydantic.Field(alias="publicLocale")
    ] = None
    allow_referrals: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowReferrals"), pydantic.Field(alias="allowReferrals")
    ]
    allow_refer_accepted: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowReferAccepted"), pydantic.Field(alias="allowReferAccepted")
    ] = None
    allow_confirm: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowConfirm"), pydantic.Field(alias="allowConfirm")
    ]
    allow_modify_booking_fee: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowModifyBookingFee"), pydantic.Field(alias="allowModifyBookingFee")
    ]
    allow_beneficiary: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowBeneficiary"), pydantic.Field(alias="allowBeneficiary")
    ]
    allow_multi_commodity: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowMultiCommodity"), pydantic.Field(alias="allowMultiCommodity")
    ]
    allow_claims: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowClaims"), pydantic.Field(alias="allowClaims")
    ]
    claim_template_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="claimTemplateId"), pydantic.Field(alias="claimTemplateId")
    ] = None
    last_invoiced_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastInvoicedAt"), pydantic.Field(alias="lastInvoicedAt")
    ] = None
    invoice_customer_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="invoiceCustomerId"), pydantic.Field(alias="invoiceCustomerId")
    ] = None
    billing_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="billingAddress"), pydantic.Field(alias="billingAddress")
    ] = None
    billing_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="billingEmail"), pydantic.Field(alias="billingEmail")
    ] = None
    require_notification: typing_extensions.Annotated[
        bool, FieldMetadata(alias="requireNotification"), pydantic.Field(alias="requireNotification")
    ]
    notification_method: typing_extensions.Annotated[
        float, FieldMetadata(alias="notificationMethod"), pydantic.Field(alias="notificationMethod")
    ]
    contact_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contactEmail"), pydantic.Field(alias="contactEmail")
    ] = None
    hide_costs: typing_extensions.Annotated[bool, FieldMetadata(alias="hideCosts"), pydantic.Field(alias="hideCosts")]
    cost_breakdown: typing_extensions.Annotated[
        OrganizationFormDtoCostBreakdown, FieldMetadata(alias="costBreakdown"), pydantic.Field(alias="costBreakdown")
    ]
    hide_zero_values: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hideZeroValues"), pydantic.Field(alias="hideZeroValues")
    ] = None
    require_confirmation: typing_extensions.Annotated[
        bool, FieldMetadata(alias="requireConfirmation"), pydantic.Field(alias="requireConfirmation")
    ]
    street: typing.Optional[str] = None
    city: typing.Optional[str] = None
    state: typing.Optional[str] = None
    postcode: typing.Optional[str] = None
    country: typing.Optional[str] = None
    formatted: typing.Optional[str] = None
    tax_ruleset_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taxRulesetId"), pydantic.Field(alias="taxRulesetId")
    ] = None
    descendants: typing.Optional[typing.List[str]] = None
    allowed_address_types: typing_extensions.Annotated[
        typing.Optional[typing.List[OrganizationFormDtoAllowedAddressTypesItem]],
        FieldMetadata(alias="allowedAddressTypes"),
        pydantic.Field(alias="allowedAddressTypes"),
    ] = None
    additional_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[OrganizationFormDtoAdditionalFieldsItem]],
        FieldMetadata(alias="additionalFields"),
        pydantic.Field(alias="additionalFields"),
    ] = None
    enforce_tracking_code: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enforceTrackingCode"), pydantic.Field(alias="enforceTrackingCode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(OrganizationFormDto)
