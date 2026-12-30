

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .participant_ecf_enrolment_deferral import ParticipantEcfEnrolmentDeferral
from .participant_ecf_enrolment_mentor_ineligible_for_funding_reason import (
    ParticipantEcfEnrolmentMentorIneligibleForFundingReason,
)
from .participant_ecf_enrolment_participant_status import ParticipantEcfEnrolmentParticipantStatus
from .participant_ecf_enrolment_participant_type import ParticipantEcfEnrolmentParticipantType
from .participant_ecf_enrolment_schedule_identifier import ParticipantEcfEnrolmentScheduleIdentifier
from .participant_ecf_enrolment_training_status import ParticipantEcfEnrolmentTrainingStatus
from .participant_ecf_enrolment_withdrawal import ParticipantEcfEnrolmentWithdrawal
from .participant_ecf_enrolment_working_pattern import ParticipantEcfEnrolmentWorkingPattern


class ParticipantEcfEnrolment(UniversalBaseModel):
    """
    The details of a participant enrolment
    """

    training_record_id: str = pydantic.Field()
    """
    The unique identifier of this participant's training record. Should the DfE dedupe a participant, this value will not change.
    """

    email: str = pydantic.Field()
    """
    The email address registered for this participant
    """

    mentor_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of this participant's mentor
    """

    school_urn: str = pydantic.Field()
    """
    The Unique Reference Number (URN) of the school that submitted this participant
    """

    participant_type: ParticipantEcfEnrolmentParticipantType = pydantic.Field()
    """
    The type of participant this record refers to
    """

    working_pattern: typing.Optional[ParticipantEcfEnrolmentWorkingPattern] = pydantic.Field(default=None)
    """
    The current working pattern of an ECT. Reported as full or part-time by the school.
    """

    cohort: str = pydantic.Field()
    """
    Indicates which call-off contract funds this participant's training. 2021 indicates a participant that has started, or will start, their training in the 2021/22 academic year.
    """

    training_status: ParticipantEcfEnrolmentTrainingStatus = pydantic.Field()
    """
    The training status of this participant, indicated by a lead provider deferring, withdrawing or resuming a participant's training.
    """

    participant_status: ParticipantEcfEnrolmentParticipantStatus = pydantic.Field()
    """
    Indicates if a participant has started at a school yet or a school or lead provider has reported they have stopped training.
    """

    eligible_for_funding: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether this participant has become eligible to receive DfE funded induction
    """

    pupil_premium_uplift: bool = pydantic.Field()
    """
    Indicates whether this ECT qualifies for an uplift payment due to pupil premium. It does not apply to mentors.
    """

    sparsity_uplift: bool = pydantic.Field()
    """
    Indicates whether this ECT qualifies for an uplift payment due to sparsity. It does not apply to mentors.
    """

    schedule_identifier: ParticipantEcfEnrolmentScheduleIdentifier = pydantic.Field()
    """
    The schedule of the participant
    """

    delivery_partner_id: str = pydantic.Field()
    """
    Unique ID of the delivery partner associated with the participant
    """

    withdrawal: typing.Optional[ParticipantEcfEnrolmentWithdrawal] = pydantic.Field(default=None)
    """
    The details of a participant withdrawal
    """

    deferral: typing.Optional[ParticipantEcfEnrolmentDeferral] = pydantic.Field(default=None)
    """
    The details of a participant deferral
    """

    created_at: dt.datetime = pydantic.Field()
    """
    The date and time the participant was created
    """

    induction_end_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The date when an ECT has passed or failed their induction.
    """

    most_recent_induction_period_end_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The end date of the most recent induction period for this participant
    """

    overall_induction_start_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The date the participant started their induction, reported by their appropriate body.
    """

    mentor_funding_end_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The participant mentor training completion date
    """

    cohort_changed_after_payments_frozen: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Identify participants that migrated to a new cohort as payments were frozen on their original cohort
    """

    mentor_ineligible_for_funding_reason: typing.Optional[ParticipantEcfEnrolmentMentorIneligibleForFundingReason] = (
        pydantic.Field(default=None)
    )
    """
    The reason why funding for a mentor's training has ended
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
