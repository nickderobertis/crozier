

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier(enum.StrEnum):
    """
    The new schedule of the participant
    """

    ECF_STANDARD_JANUARY = "ecf-standard-january"
    ECF_STANDARD_APRIL = "ecf-standard-april"
    ECF_STANDARD_SEPTEMBER = "ecf-standard-september"
    ECF_EXTENDED_JANUARY = "ecf-extended-january"
    ECF_EXTENDED_APRIL = "ecf-extended-april"
    ECF_EXTENDED_SEPTEMBER = "ecf-extended-september"
    ECF_REDUCED_JANUARY = "ecf-reduced-january"
    ECF_REDUCED_APRIL = "ecf-reduced-april"
    ECF_REDUCED_SEPTEMBER = "ecf-reduced-september"
    ECF_REPLACEMENT_JANUARY = "ecf-replacement-january"
    ECF_REPLACEMENT_APRIL = "ecf-replacement-april"
    ECF_REPLACEMENT_SEPTEMBER = "ecf-replacement-september"

    def visit(
        self,
        ecf_standard_january: typing.Callable[[], T_Result],
        ecf_standard_april: typing.Callable[[], T_Result],
        ecf_standard_september: typing.Callable[[], T_Result],
        ecf_extended_january: typing.Callable[[], T_Result],
        ecf_extended_april: typing.Callable[[], T_Result],
        ecf_extended_september: typing.Callable[[], T_Result],
        ecf_reduced_january: typing.Callable[[], T_Result],
        ecf_reduced_april: typing.Callable[[], T_Result],
        ecf_reduced_september: typing.Callable[[], T_Result],
        ecf_replacement_january: typing.Callable[[], T_Result],
        ecf_replacement_april: typing.Callable[[], T_Result],
        ecf_replacement_september: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_STANDARD_JANUARY:
            return ecf_standard_january()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_STANDARD_APRIL:
            return ecf_standard_april()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_STANDARD_SEPTEMBER:
            return ecf_standard_september()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_EXTENDED_JANUARY:
            return ecf_extended_january()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_EXTENDED_APRIL:
            return ecf_extended_april()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_EXTENDED_SEPTEMBER:
            return ecf_extended_september()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_REDUCED_JANUARY:
            return ecf_reduced_january()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_REDUCED_APRIL:
            return ecf_reduced_april()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_REDUCED_SEPTEMBER:
            return ecf_reduced_september()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_REPLACEMENT_JANUARY:
            return ecf_replacement_january()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_REPLACEMENT_APRIL:
            return ecf_replacement_april()
        if self is ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_REPLACEMENT_SEPTEMBER:
            return ecf_replacement_september()
