

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .declaration_create_attributes_course_identifier import DeclarationCreateAttributesCourseIdentifier
from .declaration_create_attributes_declaration_type import DeclarationCreateAttributesDeclarationType
from .declaration_create_attributes_evidence_held import DeclarationCreateAttributesEvidenceHeld
from .declaration_create_attributes_ineligible_for_funding_reason import (
    DeclarationCreateAttributesIneligibleForFundingReason,
)
from .declaration_create_attributes_state import DeclarationCreateAttributesState


class DeclarationCreateAttributes(UniversalBaseModel):
    participant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the participant.
    """

    declaration_type: typing.Optional[DeclarationCreateAttributesDeclarationType] = pydantic.Field(default=None)
    """
    The event declaration type.
    """

    declaration_date: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The event declaration date.
    """

    course_identifier: typing.Optional[DeclarationCreateAttributesCourseIdentifier] = pydantic.Field(default=None)
    """
    The type of course the participant is enrolled in.
    """

    state: typing.Optional[DeclarationCreateAttributesState] = pydantic.Field(default=None)
    """
    Indicates the state of this payment declaration.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date the declaration was last updated.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date the declaration was created.
    """

    delivery_partner_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique ID of the delivery partner associated with the participant at the time the declaration was created.
    """

    statement_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique ID of the statement the declaration will be paid as part of.
    """

    clawback_statement_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique ID of the statement to which the declaration will be clawed back on, if any.
    """

    ineligible_for_funding_reason: typing.Optional[DeclarationCreateAttributesIneligibleForFundingReason] = (
        pydantic.Field(default=None)
    )
    """
    If the declaration is ineligible, the reason why.
    """

    mentor_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique ID of the ECT’s mentor.
    """

    uplift_paid: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If participant is eligible for uplift, whether it has been paid as part of this declaration.
    """

    evidence_held: typing.Optional[DeclarationCreateAttributesEvidenceHeld] = pydantic.Field(default=None)
    """
    The type of evidence the lead provider holds on their platform to demonstrate the participant has met the retention criteria for the current milestone period. For retained-2 declarations, providers will need to confirm if the engagement threshold has been reached and only accept either the ‘75-percent-engagement-met’ or ‘75-percent-engagement-met-reduced-induction’ values.
    """

    lead_provider_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the provider that submitted the declaration.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
