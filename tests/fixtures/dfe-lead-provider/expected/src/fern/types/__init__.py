



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bad_request_response import BadRequestResponse
    from .bad_request_response_errors_item import BadRequestResponseErrorsItem
    from .declaration import Declaration
    from .declaration_attributes import DeclarationAttributes
    from .declaration_attributes_course_identifier import DeclarationAttributesCourseIdentifier
    from .declaration_attributes_declaration_type import DeclarationAttributesDeclarationType
    from .declaration_attributes_evidence_held import DeclarationAttributesEvidenceHeld
    from .declaration_attributes_ineligible_for_funding_reason import DeclarationAttributesIneligibleForFundingReason
    from .declaration_attributes_state import DeclarationAttributesState
    from .declaration_create import DeclarationCreate
    from .declaration_create_attributes import DeclarationCreateAttributes
    from .declaration_create_attributes_course_identifier import DeclarationCreateAttributesCourseIdentifier
    from .declaration_create_attributes_declaration_type import DeclarationCreateAttributesDeclarationType
    from .declaration_create_attributes_evidence_held import DeclarationCreateAttributesEvidenceHeld
    from .declaration_create_attributes_ineligible_for_funding_reason import (
        DeclarationCreateAttributesIneligibleForFundingReason,
    )
    from .declaration_create_attributes_state import DeclarationCreateAttributesState
    from .declaration_create_response import DeclarationCreateResponse
    from .declaration_create_type import DeclarationCreateType
    from .declaration_post2024ect_completed_attributes import DeclarationPost2024EctCompletedAttributes
    from .declaration_post2024ect_completed_attributes_course_identifier import (
        DeclarationPost2024EctCompletedAttributesCourseIdentifier,
    )
    from .declaration_post2024ect_completed_attributes_declaration_type import (
        DeclarationPost2024EctCompletedAttributesDeclarationType,
    )
    from .declaration_post2024ect_completed_attributes_evidence_held import (
        DeclarationPost2024EctCompletedAttributesEvidenceHeld,
    )
    from .declaration_post2024ect_data_request import DeclarationPost2024EctDataRequest
    from .declaration_post2024ect_data_request_attributes import DeclarationPost2024EctDataRequestAttributes
    from .declaration_post2024ect_data_request_type import DeclarationPost2024EctDataRequestType
    from .declaration_post2024ect_extended_attributes import DeclarationPost2024EctExtendedAttributes
    from .declaration_post2024ect_extended_attributes_course_identifier import (
        DeclarationPost2024EctExtendedAttributesCourseIdentifier,
    )
    from .declaration_post2024ect_extended_attributes_declaration_type import (
        DeclarationPost2024EctExtendedAttributesDeclarationType,
    )
    from .declaration_post2024ect_extended_attributes_evidence_held import (
        DeclarationPost2024EctExtendedAttributesEvidenceHeld,
    )
    from .declaration_post2024ect_retained_attributes import DeclarationPost2024EctRetainedAttributes
    from .declaration_post2024ect_retained_attributes_course_identifier import (
        DeclarationPost2024EctRetainedAttributesCourseIdentifier,
    )
    from .declaration_post2024ect_retained_attributes_declaration_type import (
        DeclarationPost2024EctRetainedAttributesDeclarationType,
    )
    from .declaration_post2024ect_retained_attributes_evidence_held import (
        DeclarationPost2024EctRetainedAttributesEvidenceHeld,
    )
    from .declaration_post2024ect_started_attributes import DeclarationPost2024EctStartedAttributes
    from .declaration_post2024ect_started_attributes_course_identifier import (
        DeclarationPost2024EctStartedAttributesCourseIdentifier,
    )
    from .declaration_post2024ect_started_attributes_declaration_type import (
        DeclarationPost2024EctStartedAttributesDeclarationType,
    )
    from .declaration_post2024ect_started_attributes_evidence_held import (
        DeclarationPost2024EctStartedAttributesEvidenceHeld,
    )
    from .declaration_post2024mentor_completed_attributes import DeclarationPost2024MentorCompletedAttributes
    from .declaration_post2024mentor_completed_attributes_course_identifier import (
        DeclarationPost2024MentorCompletedAttributesCourseIdentifier,
    )
    from .declaration_post2024mentor_completed_attributes_evidence_held import (
        DeclarationPost2024MentorCompletedAttributesEvidenceHeld,
    )
    from .declaration_post2024mentor_data_request import DeclarationPost2024MentorDataRequest
    from .declaration_post2024mentor_data_request_attributes import (
        DeclarationPost2024MentorDataRequestAttributes,
        DeclarationPost2024MentorDataRequestAttributes_Completed,
        DeclarationPost2024MentorDataRequestAttributes_Started,
    )
    from .declaration_post2024mentor_data_request_type import DeclarationPost2024MentorDataRequestType
    from .declaration_post2024mentor_started_attributes import DeclarationPost2024MentorStartedAttributes
    from .declaration_post2024mentor_started_attributes_course_identifier import (
        DeclarationPost2024MentorStartedAttributesCourseIdentifier,
    )
    from .declaration_post2024mentor_started_attributes_evidence_held import (
        DeclarationPost2024MentorStartedAttributesEvidenceHeld,
    )
    from .declaration_pre2025completed_attributes import DeclarationPre2025CompletedAttributes
    from .declaration_pre2025completed_attributes_course_identifier import (
        DeclarationPre2025CompletedAttributesCourseIdentifier,
    )
    from .declaration_pre2025completed_attributes_declaration_type import (
        DeclarationPre2025CompletedAttributesDeclarationType,
    )
    from .declaration_pre2025completed_attributes_evidence_held import DeclarationPre2025CompletedAttributesEvidenceHeld
    from .declaration_pre2025data_request import DeclarationPre2025DataRequest
    from .declaration_pre2025data_request_attributes import DeclarationPre2025DataRequestAttributes
    from .declaration_pre2025data_request_type import DeclarationPre2025DataRequestType
    from .declaration_pre2025extended_attributes import DeclarationPre2025ExtendedAttributes
    from .declaration_pre2025extended_attributes_course_identifier import (
        DeclarationPre2025ExtendedAttributesCourseIdentifier,
    )
    from .declaration_pre2025extended_attributes_declaration_type import (
        DeclarationPre2025ExtendedAttributesDeclarationType,
    )
    from .declaration_pre2025extended_attributes_evidence_held import DeclarationPre2025ExtendedAttributesEvidenceHeld
    from .declaration_pre2025retained_attributes import DeclarationPre2025RetainedAttributes
    from .declaration_pre2025retained_attributes_course_identifier import (
        DeclarationPre2025RetainedAttributesCourseIdentifier,
    )
    from .declaration_pre2025retained_attributes_declaration_type import (
        DeclarationPre2025RetainedAttributesDeclarationType,
    )
    from .declaration_pre2025retained_attributes_evidence_held import DeclarationPre2025RetainedAttributesEvidenceHeld
    from .declaration_pre2025started_attributes import DeclarationPre2025StartedAttributes
    from .declaration_pre2025started_attributes_course_identifier import (
        DeclarationPre2025StartedAttributesCourseIdentifier,
    )
    from .declaration_pre2025started_attributes_declaration_type import (
        DeclarationPre2025StartedAttributesDeclarationType,
    )
    from .declaration_response import DeclarationResponse
    from .declaration_type import DeclarationType
    from .declarations_filter import DeclarationsFilter
    from .declarations_response import DeclarationsResponse
    from .delivery_partner import DeliveryPartner
    from .delivery_partner_attributes import DeliveryPartnerAttributes
    from .delivery_partner_response import DeliveryPartnerResponse
    from .delivery_partner_type import DeliveryPartnerType
    from .delivery_partners_filter import DeliveryPartnersFilter
    from .delivery_partners_response import DeliveryPartnersResponse
    from .id_attribute import IdAttribute
    from .not_found_response import NotFoundResponse
    from .not_found_response_errors_item import NotFoundResponseErrorsItem
    from .pagination_filter import PaginationFilter
    from .participant import Participant
    from .participant_attributes import ParticipantAttributes
    from .participant_ecf_enrolment import ParticipantEcfEnrolment
    from .participant_ecf_enrolment_deferral import ParticipantEcfEnrolmentDeferral
    from .participant_ecf_enrolment_deferral_reason import ParticipantEcfEnrolmentDeferralReason
    from .participant_ecf_enrolment_mentor_ineligible_for_funding_reason import (
        ParticipantEcfEnrolmentMentorIneligibleForFundingReason,
    )
    from .participant_ecf_enrolment_participant_status import ParticipantEcfEnrolmentParticipantStatus
    from .participant_ecf_enrolment_participant_type import ParticipantEcfEnrolmentParticipantType
    from .participant_ecf_enrolment_schedule_identifier import ParticipantEcfEnrolmentScheduleIdentifier
    from .participant_ecf_enrolment_training_status import ParticipantEcfEnrolmentTrainingStatus
    from .participant_ecf_enrolment_withdrawal import ParticipantEcfEnrolmentWithdrawal
    from .participant_ecf_enrolment_withdrawal_reason import ParticipantEcfEnrolmentWithdrawalReason
    from .participant_ecf_enrolment_working_pattern import ParticipantEcfEnrolmentWorkingPattern
    from .participant_id_change import ParticipantIdChange
    from .participant_response import ParticipantResponse
    from .participant_transfer import ParticipantTransfer
    from .participant_transfer_attributes import ParticipantTransferAttributes
    from .participant_transfer_type import ParticipantTransferType
    from .participant_transfers_response import ParticipantTransfersResponse
    from .participant_transfers_transfer import ParticipantTransfersTransfer
    from .participant_transfers_transfer_joining import ParticipantTransfersTransferJoining
    from .participant_transfers_transfer_leaving import ParticipantTransfersTransferLeaving
    from .participant_transfers_transfer_status import ParticipantTransfersTransferStatus
    from .participant_transfers_transfer_transfer_type import ParticipantTransfersTransferTransferType
    from .participant_type import ParticipantType
    from .participants_filter import ParticipantsFilter
    from .participants_filter_training_status import ParticipantsFilterTrainingStatus
    from .participants_response import ParticipantsResponse
    from .participants_transfers_filter import ParticipantsTransfersFilter
    from .participants_transfers_response import ParticipantsTransfersResponse
    from .partnership import Partnership
    from .partnership_attributes import PartnershipAttributes
    from .partnership_response import PartnershipResponse
    from .partnership_type import PartnershipType
    from .partnerships_filter import PartnershipsFilter
    from .partnerships_response import PartnershipsResponse
    from .school import School
    from .school_attributes import SchoolAttributes
    from .school_attributes_induction_programme_choice import SchoolAttributesInductionProgrammeChoice
    from .school_filter import SchoolFilter
    from .school_response import SchoolResponse
    from .school_type import SchoolType
    from .schools_filter import SchoolsFilter
    from .schools_response import SchoolsResponse
    from .sorting_timestamps import SortingTimestamps
    from .statement import Statement
    from .statement_attributes import StatementAttributes
    from .statement_response import StatementResponse
    from .statement_type import StatementType
    from .statements_filter import StatementsFilter
    from .statements_response import StatementsResponse
    from .unauthorised_response import UnauthorisedResponse
    from .unfunded_mentor import UnfundedMentor
    from .unfunded_mentor_attributes import UnfundedMentorAttributes
    from .unfunded_mentor_response import UnfundedMentorResponse
    from .unfunded_mentor_type import UnfundedMentorType
    from .unfunded_mentors_filter import UnfundedMentorsFilter
    from .unfunded_mentors_response import UnfundedMentorsResponse
    from .unprocessable_content_response import UnprocessableContentResponse
    from .unprocessable_content_response_errors_item import UnprocessableContentResponseErrorsItem
_dynamic_imports: typing.Dict[str, str] = {
    "BadRequestResponse": ".bad_request_response",
    "BadRequestResponseErrorsItem": ".bad_request_response_errors_item",
    "Declaration": ".declaration",
    "DeclarationAttributes": ".declaration_attributes",
    "DeclarationAttributesCourseIdentifier": ".declaration_attributes_course_identifier",
    "DeclarationAttributesDeclarationType": ".declaration_attributes_declaration_type",
    "DeclarationAttributesEvidenceHeld": ".declaration_attributes_evidence_held",
    "DeclarationAttributesIneligibleForFundingReason": ".declaration_attributes_ineligible_for_funding_reason",
    "DeclarationAttributesState": ".declaration_attributes_state",
    "DeclarationCreate": ".declaration_create",
    "DeclarationCreateAttributes": ".declaration_create_attributes",
    "DeclarationCreateAttributesCourseIdentifier": ".declaration_create_attributes_course_identifier",
    "DeclarationCreateAttributesDeclarationType": ".declaration_create_attributes_declaration_type",
    "DeclarationCreateAttributesEvidenceHeld": ".declaration_create_attributes_evidence_held",
    "DeclarationCreateAttributesIneligibleForFundingReason": ".declaration_create_attributes_ineligible_for_funding_reason",
    "DeclarationCreateAttributesState": ".declaration_create_attributes_state",
    "DeclarationCreateResponse": ".declaration_create_response",
    "DeclarationCreateType": ".declaration_create_type",
    "DeclarationPost2024EctCompletedAttributes": ".declaration_post2024ect_completed_attributes",
    "DeclarationPost2024EctCompletedAttributesCourseIdentifier": ".declaration_post2024ect_completed_attributes_course_identifier",
    "DeclarationPost2024EctCompletedAttributesDeclarationType": ".declaration_post2024ect_completed_attributes_declaration_type",
    "DeclarationPost2024EctCompletedAttributesEvidenceHeld": ".declaration_post2024ect_completed_attributes_evidence_held",
    "DeclarationPost2024EctDataRequest": ".declaration_post2024ect_data_request",
    "DeclarationPost2024EctDataRequestAttributes": ".declaration_post2024ect_data_request_attributes",
    "DeclarationPost2024EctDataRequestType": ".declaration_post2024ect_data_request_type",
    "DeclarationPost2024EctExtendedAttributes": ".declaration_post2024ect_extended_attributes",
    "DeclarationPost2024EctExtendedAttributesCourseIdentifier": ".declaration_post2024ect_extended_attributes_course_identifier",
    "DeclarationPost2024EctExtendedAttributesDeclarationType": ".declaration_post2024ect_extended_attributes_declaration_type",
    "DeclarationPost2024EctExtendedAttributesEvidenceHeld": ".declaration_post2024ect_extended_attributes_evidence_held",
    "DeclarationPost2024EctRetainedAttributes": ".declaration_post2024ect_retained_attributes",
    "DeclarationPost2024EctRetainedAttributesCourseIdentifier": ".declaration_post2024ect_retained_attributes_course_identifier",
    "DeclarationPost2024EctRetainedAttributesDeclarationType": ".declaration_post2024ect_retained_attributes_declaration_type",
    "DeclarationPost2024EctRetainedAttributesEvidenceHeld": ".declaration_post2024ect_retained_attributes_evidence_held",
    "DeclarationPost2024EctStartedAttributes": ".declaration_post2024ect_started_attributes",
    "DeclarationPost2024EctStartedAttributesCourseIdentifier": ".declaration_post2024ect_started_attributes_course_identifier",
    "DeclarationPost2024EctStartedAttributesDeclarationType": ".declaration_post2024ect_started_attributes_declaration_type",
    "DeclarationPost2024EctStartedAttributesEvidenceHeld": ".declaration_post2024ect_started_attributes_evidence_held",
    "DeclarationPost2024MentorCompletedAttributes": ".declaration_post2024mentor_completed_attributes",
    "DeclarationPost2024MentorCompletedAttributesCourseIdentifier": ".declaration_post2024mentor_completed_attributes_course_identifier",
    "DeclarationPost2024MentorCompletedAttributesEvidenceHeld": ".declaration_post2024mentor_completed_attributes_evidence_held",
    "DeclarationPost2024MentorDataRequest": ".declaration_post2024mentor_data_request",
    "DeclarationPost2024MentorDataRequestAttributes": ".declaration_post2024mentor_data_request_attributes",
    "DeclarationPost2024MentorDataRequestAttributes_Completed": ".declaration_post2024mentor_data_request_attributes",
    "DeclarationPost2024MentorDataRequestAttributes_Started": ".declaration_post2024mentor_data_request_attributes",
    "DeclarationPost2024MentorDataRequestType": ".declaration_post2024mentor_data_request_type",
    "DeclarationPost2024MentorStartedAttributes": ".declaration_post2024mentor_started_attributes",
    "DeclarationPost2024MentorStartedAttributesCourseIdentifier": ".declaration_post2024mentor_started_attributes_course_identifier",
    "DeclarationPost2024MentorStartedAttributesEvidenceHeld": ".declaration_post2024mentor_started_attributes_evidence_held",
    "DeclarationPre2025CompletedAttributes": ".declaration_pre2025completed_attributes",
    "DeclarationPre2025CompletedAttributesCourseIdentifier": ".declaration_pre2025completed_attributes_course_identifier",
    "DeclarationPre2025CompletedAttributesDeclarationType": ".declaration_pre2025completed_attributes_declaration_type",
    "DeclarationPre2025CompletedAttributesEvidenceHeld": ".declaration_pre2025completed_attributes_evidence_held",
    "DeclarationPre2025DataRequest": ".declaration_pre2025data_request",
    "DeclarationPre2025DataRequestAttributes": ".declaration_pre2025data_request_attributes",
    "DeclarationPre2025DataRequestType": ".declaration_pre2025data_request_type",
    "DeclarationPre2025ExtendedAttributes": ".declaration_pre2025extended_attributes",
    "DeclarationPre2025ExtendedAttributesCourseIdentifier": ".declaration_pre2025extended_attributes_course_identifier",
    "DeclarationPre2025ExtendedAttributesDeclarationType": ".declaration_pre2025extended_attributes_declaration_type",
    "DeclarationPre2025ExtendedAttributesEvidenceHeld": ".declaration_pre2025extended_attributes_evidence_held",
    "DeclarationPre2025RetainedAttributes": ".declaration_pre2025retained_attributes",
    "DeclarationPre2025RetainedAttributesCourseIdentifier": ".declaration_pre2025retained_attributes_course_identifier",
    "DeclarationPre2025RetainedAttributesDeclarationType": ".declaration_pre2025retained_attributes_declaration_type",
    "DeclarationPre2025RetainedAttributesEvidenceHeld": ".declaration_pre2025retained_attributes_evidence_held",
    "DeclarationPre2025StartedAttributes": ".declaration_pre2025started_attributes",
    "DeclarationPre2025StartedAttributesCourseIdentifier": ".declaration_pre2025started_attributes_course_identifier",
    "DeclarationPre2025StartedAttributesDeclarationType": ".declaration_pre2025started_attributes_declaration_type",
    "DeclarationResponse": ".declaration_response",
    "DeclarationType": ".declaration_type",
    "DeclarationsFilter": ".declarations_filter",
    "DeclarationsResponse": ".declarations_response",
    "DeliveryPartner": ".delivery_partner",
    "DeliveryPartnerAttributes": ".delivery_partner_attributes",
    "DeliveryPartnerResponse": ".delivery_partner_response",
    "DeliveryPartnerType": ".delivery_partner_type",
    "DeliveryPartnersFilter": ".delivery_partners_filter",
    "DeliveryPartnersResponse": ".delivery_partners_response",
    "IdAttribute": ".id_attribute",
    "NotFoundResponse": ".not_found_response",
    "NotFoundResponseErrorsItem": ".not_found_response_errors_item",
    "PaginationFilter": ".pagination_filter",
    "Participant": ".participant",
    "ParticipantAttributes": ".participant_attributes",
    "ParticipantEcfEnrolment": ".participant_ecf_enrolment",
    "ParticipantEcfEnrolmentDeferral": ".participant_ecf_enrolment_deferral",
    "ParticipantEcfEnrolmentDeferralReason": ".participant_ecf_enrolment_deferral_reason",
    "ParticipantEcfEnrolmentMentorIneligibleForFundingReason": ".participant_ecf_enrolment_mentor_ineligible_for_funding_reason",
    "ParticipantEcfEnrolmentParticipantStatus": ".participant_ecf_enrolment_participant_status",
    "ParticipantEcfEnrolmentParticipantType": ".participant_ecf_enrolment_participant_type",
    "ParticipantEcfEnrolmentScheduleIdentifier": ".participant_ecf_enrolment_schedule_identifier",
    "ParticipantEcfEnrolmentTrainingStatus": ".participant_ecf_enrolment_training_status",
    "ParticipantEcfEnrolmentWithdrawal": ".participant_ecf_enrolment_withdrawal",
    "ParticipantEcfEnrolmentWithdrawalReason": ".participant_ecf_enrolment_withdrawal_reason",
    "ParticipantEcfEnrolmentWorkingPattern": ".participant_ecf_enrolment_working_pattern",
    "ParticipantIdChange": ".participant_id_change",
    "ParticipantResponse": ".participant_response",
    "ParticipantTransfer": ".participant_transfer",
    "ParticipantTransferAttributes": ".participant_transfer_attributes",
    "ParticipantTransferType": ".participant_transfer_type",
    "ParticipantTransfersResponse": ".participant_transfers_response",
    "ParticipantTransfersTransfer": ".participant_transfers_transfer",
    "ParticipantTransfersTransferJoining": ".participant_transfers_transfer_joining",
    "ParticipantTransfersTransferLeaving": ".participant_transfers_transfer_leaving",
    "ParticipantTransfersTransferStatus": ".participant_transfers_transfer_status",
    "ParticipantTransfersTransferTransferType": ".participant_transfers_transfer_transfer_type",
    "ParticipantType": ".participant_type",
    "ParticipantsFilter": ".participants_filter",
    "ParticipantsFilterTrainingStatus": ".participants_filter_training_status",
    "ParticipantsResponse": ".participants_response",
    "ParticipantsTransfersFilter": ".participants_transfers_filter",
    "ParticipantsTransfersResponse": ".participants_transfers_response",
    "Partnership": ".partnership",
    "PartnershipAttributes": ".partnership_attributes",
    "PartnershipResponse": ".partnership_response",
    "PartnershipType": ".partnership_type",
    "PartnershipsFilter": ".partnerships_filter",
    "PartnershipsResponse": ".partnerships_response",
    "School": ".school",
    "SchoolAttributes": ".school_attributes",
    "SchoolAttributesInductionProgrammeChoice": ".school_attributes_induction_programme_choice",
    "SchoolFilter": ".school_filter",
    "SchoolResponse": ".school_response",
    "SchoolType": ".school_type",
    "SchoolsFilter": ".schools_filter",
    "SchoolsResponse": ".schools_response",
    "SortingTimestamps": ".sorting_timestamps",
    "Statement": ".statement",
    "StatementAttributes": ".statement_attributes",
    "StatementResponse": ".statement_response",
    "StatementType": ".statement_type",
    "StatementsFilter": ".statements_filter",
    "StatementsResponse": ".statements_response",
    "UnauthorisedResponse": ".unauthorised_response",
    "UnfundedMentor": ".unfunded_mentor",
    "UnfundedMentorAttributes": ".unfunded_mentor_attributes",
    "UnfundedMentorResponse": ".unfunded_mentor_response",
    "UnfundedMentorType": ".unfunded_mentor_type",
    "UnfundedMentorsFilter": ".unfunded_mentors_filter",
    "UnfundedMentorsResponse": ".unfunded_mentors_response",
    "UnprocessableContentResponse": ".unprocessable_content_response",
    "UnprocessableContentResponseErrorsItem": ".unprocessable_content_response_errors_item",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "BadRequestResponse",
    "BadRequestResponseErrorsItem",
    "Declaration",
    "DeclarationAttributes",
    "DeclarationAttributesCourseIdentifier",
    "DeclarationAttributesDeclarationType",
    "DeclarationAttributesEvidenceHeld",
    "DeclarationAttributesIneligibleForFundingReason",
    "DeclarationAttributesState",
    "DeclarationCreate",
    "DeclarationCreateAttributes",
    "DeclarationCreateAttributesCourseIdentifier",
    "DeclarationCreateAttributesDeclarationType",
    "DeclarationCreateAttributesEvidenceHeld",
    "DeclarationCreateAttributesIneligibleForFundingReason",
    "DeclarationCreateAttributesState",
    "DeclarationCreateResponse",
    "DeclarationCreateType",
    "DeclarationPost2024EctCompletedAttributes",
    "DeclarationPost2024EctCompletedAttributesCourseIdentifier",
    "DeclarationPost2024EctCompletedAttributesDeclarationType",
    "DeclarationPost2024EctCompletedAttributesEvidenceHeld",
    "DeclarationPost2024EctDataRequest",
    "DeclarationPost2024EctDataRequestAttributes",
    "DeclarationPost2024EctDataRequestType",
    "DeclarationPost2024EctExtendedAttributes",
    "DeclarationPost2024EctExtendedAttributesCourseIdentifier",
    "DeclarationPost2024EctExtendedAttributesDeclarationType",
    "DeclarationPost2024EctExtendedAttributesEvidenceHeld",
    "DeclarationPost2024EctRetainedAttributes",
    "DeclarationPost2024EctRetainedAttributesCourseIdentifier",
    "DeclarationPost2024EctRetainedAttributesDeclarationType",
    "DeclarationPost2024EctRetainedAttributesEvidenceHeld",
    "DeclarationPost2024EctStartedAttributes",
    "DeclarationPost2024EctStartedAttributesCourseIdentifier",
    "DeclarationPost2024EctStartedAttributesDeclarationType",
    "DeclarationPost2024EctStartedAttributesEvidenceHeld",
    "DeclarationPost2024MentorCompletedAttributes",
    "DeclarationPost2024MentorCompletedAttributesCourseIdentifier",
    "DeclarationPost2024MentorCompletedAttributesEvidenceHeld",
    "DeclarationPost2024MentorDataRequest",
    "DeclarationPost2024MentorDataRequestAttributes",
    "DeclarationPost2024MentorDataRequestAttributes_Completed",
    "DeclarationPost2024MentorDataRequestAttributes_Started",
    "DeclarationPost2024MentorDataRequestType",
    "DeclarationPost2024MentorStartedAttributes",
    "DeclarationPost2024MentorStartedAttributesCourseIdentifier",
    "DeclarationPost2024MentorStartedAttributesEvidenceHeld",
    "DeclarationPre2025CompletedAttributes",
    "DeclarationPre2025CompletedAttributesCourseIdentifier",
    "DeclarationPre2025CompletedAttributesDeclarationType",
    "DeclarationPre2025CompletedAttributesEvidenceHeld",
    "DeclarationPre2025DataRequest",
    "DeclarationPre2025DataRequestAttributes",
    "DeclarationPre2025DataRequestType",
    "DeclarationPre2025ExtendedAttributes",
    "DeclarationPre2025ExtendedAttributesCourseIdentifier",
    "DeclarationPre2025ExtendedAttributesDeclarationType",
    "DeclarationPre2025ExtendedAttributesEvidenceHeld",
    "DeclarationPre2025RetainedAttributes",
    "DeclarationPre2025RetainedAttributesCourseIdentifier",
    "DeclarationPre2025RetainedAttributesDeclarationType",
    "DeclarationPre2025RetainedAttributesEvidenceHeld",
    "DeclarationPre2025StartedAttributes",
    "DeclarationPre2025StartedAttributesCourseIdentifier",
    "DeclarationPre2025StartedAttributesDeclarationType",
    "DeclarationResponse",
    "DeclarationType",
    "DeclarationsFilter",
    "DeclarationsResponse",
    "DeliveryPartner",
    "DeliveryPartnerAttributes",
    "DeliveryPartnerResponse",
    "DeliveryPartnerType",
    "DeliveryPartnersFilter",
    "DeliveryPartnersResponse",
    "IdAttribute",
    "NotFoundResponse",
    "NotFoundResponseErrorsItem",
    "PaginationFilter",
    "Participant",
    "ParticipantAttributes",
    "ParticipantEcfEnrolment",
    "ParticipantEcfEnrolmentDeferral",
    "ParticipantEcfEnrolmentDeferralReason",
    "ParticipantEcfEnrolmentMentorIneligibleForFundingReason",
    "ParticipantEcfEnrolmentParticipantStatus",
    "ParticipantEcfEnrolmentParticipantType",
    "ParticipantEcfEnrolmentScheduleIdentifier",
    "ParticipantEcfEnrolmentTrainingStatus",
    "ParticipantEcfEnrolmentWithdrawal",
    "ParticipantEcfEnrolmentWithdrawalReason",
    "ParticipantEcfEnrolmentWorkingPattern",
    "ParticipantIdChange",
    "ParticipantResponse",
    "ParticipantTransfer",
    "ParticipantTransferAttributes",
    "ParticipantTransferType",
    "ParticipantTransfersResponse",
    "ParticipantTransfersTransfer",
    "ParticipantTransfersTransferJoining",
    "ParticipantTransfersTransferLeaving",
    "ParticipantTransfersTransferStatus",
    "ParticipantTransfersTransferTransferType",
    "ParticipantType",
    "ParticipantsFilter",
    "ParticipantsFilterTrainingStatus",
    "ParticipantsResponse",
    "ParticipantsTransfersFilter",
    "ParticipantsTransfersResponse",
    "Partnership",
    "PartnershipAttributes",
    "PartnershipResponse",
    "PartnershipType",
    "PartnershipsFilter",
    "PartnershipsResponse",
    "School",
    "SchoolAttributes",
    "SchoolAttributesInductionProgrammeChoice",
    "SchoolFilter",
    "SchoolResponse",
    "SchoolType",
    "SchoolsFilter",
    "SchoolsResponse",
    "SortingTimestamps",
    "Statement",
    "StatementAttributes",
    "StatementResponse",
    "StatementType",
    "StatementsFilter",
    "StatementsResponse",
    "UnauthorisedResponse",
    "UnfundedMentor",
    "UnfundedMentorAttributes",
    "UnfundedMentorResponse",
    "UnfundedMentorType",
    "UnfundedMentorsFilter",
    "UnfundedMentorsResponse",
    "UnprocessableContentResponse",
    "UnprocessableContentResponseErrorsItem",
]
