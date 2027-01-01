

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_suggestion import ApplicationSuggestion
from .eligibility_response_reason_code import EligibilityResponseReasonCode


class EligibilityResponse(UniversalBaseModel):
    """
    Eligibility result: which application(s) the citizen should be offered, plus the supporting facts.
    """

    suggestions: typing.Optional[typing.List[ApplicationSuggestion]] = pydantic.Field(default=None)
    """
    Suggested applications, ordered with the recommended one first.
    """

    reason_code: typing_extensions.Annotated[
        typing.Optional[EligibilityResponseReasonCode],
        FieldMetadata(alias="reasonCode"),
        pydantic.Field(alias="reasonCode", description="Machine-readable code for the gate that drove the suggestion"),
    ] = None
    """
    Machine-readable code for the gate that drove the suggestion
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable Swedish explanation of the suggestion
    """

    intro_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="introText"),
        pydantic.Field(
            alias="introText",
            description="Swedish introduction shown to the citizen above the suggestion list, phrased for one or two applicants. Null when no application can be offered.",
        ),
    ] = None
    """
    Swedish introduction shown to the citizen above the suggestion list, phrased for one or two applicants. Null when no application can be offered.
    """

    exists_in_cm: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="existsInCm"),
        pydantic.Field(
            alias="existsInCm",
            description="True when the applicant already has a financial assistance errand in caremanagement",
        ),
    ] = None
    """
    True when the applicant already has a financial assistance errand in caremanagement
    """

    exists_in_lc: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="existsInLc"),
        pydantic.Field(
            alias="existsInLc",
            description="True when the applicant has a financial assistance footprint in Lifecare (actualisation/decision/calculation)",
        ),
    ] = None
    """
    True when the applicant has a financial assistance footprint in Lifecare (actualisation/decision/calculation)
    """

    has_open_case: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasOpenCase"),
        pydantic.Field(
            alias="hasOpenCase",
            description="True when Lifecare shows an actualisation with an open status, false when the statuses were readable but none is open, null when no actualisation carried a readable status (or Lifecare was not reached).",
        ),
    ] = None
    """
    True when Lifecare shows an actualisation with an open status, false when the statuses were readable but none is open, null when no actualisation carried a readable status (or Lifecare was not reached).
    """

    marital_status_matches: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="maritalStatusMatches"),
        pydantic.Field(
            alias="maritalStatusMatches",
            description="Whether the requested marital status (alone vs with a partner) matches the previous application. Null when not evaluated (no existing case).",
        ),
    ] = None
    """
    Whether the requested marital status (alone vs with a partner) matches the previous application. Null when not evaluated (no existing case).
    """

    window_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="windowDays"),
        pydantic.Field(
            alias="windowDays",
            description="The staleness bound in days applied to ongoing caremanagement applications in the per-month check",
        ),
    ] = None
    """
    The staleness bound in days applied to ongoing caremanagement applications in the per-month check
    """

    application_exists_this_month: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="applicationExistsThisMonth"),
        pydantic.Field(
            alias="applicationExistsThisMonth",
            description="True when the current month is already taken — an ongoing application in caremanagement, or a decision in Lifecare",
        ),
    ] = None
    """
    True when the current month is already taken — an ongoing application in caremanagement, or a decision in Lifecare
    """

    application_exists_next_month: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="applicationExistsNextMonth"),
        pydantic.Field(
            alias="applicationExistsNextMonth",
            description="True when next month is already taken — an ongoing application in caremanagement, or a decision in Lifecare",
        ),
    ] = None
    """
    True when next month is already taken — an ongoing application in caremanagement, or a decision in Lifecare
    """

    current_month_decided: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="currentMonthDecided"),
        pydantic.Field(
            alias="currentMonthDecided",
            description="True when Lifecare shows a decision for the current month (the current month is decided/closed)",
        ),
    ] = None
    """
    True when Lifecare shows a decision for the current month (the current month is decided/closed)
    """

    previous_month_decided: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="previousMonthDecided"),
        pydantic.Field(
            alias="previousMonthDecided", description="True when Lifecare shows a decision for the previous month"
        ),
    ] = None
    """
    True when Lifecare shows a decision for the previous month
    """

    month_before_previous_decided: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="monthBeforePreviousDecided"),
        pydantic.Field(
            alias="monthBeforePreviousDecided",
            description="True when Lifecare shows a decision for the month before the previous one",
        ),
    ] = None
    """
    True when Lifecare shows a decision for the month before the previous one
    """

    latest_decision_period_month: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="latestDecisionPeriodMonth"),
        pydantic.Field(
            alias="latestDecisionPeriodMonth",
            description="Month (1-12) of the most recent Lifecare decision, when one exists",
        ),
    ] = None
    """
    Month (1-12) of the most recent Lifecare decision, when one exists
    """

    latest_decision_period_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="latestDecisionPeriodYear"),
        pydantic.Field(
            alias="latestDecisionPeriodYear", description="Year of the most recent Lifecare decision, when one exists"
        ),
    ] = None
    """
    Year of the most recent Lifecare decision, when one exists
    """

    has_previous_calculation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasPreviousCalculation"),
        pydantic.Field(alias="hasPreviousCalculation", description="True when Lifecare shows a previous calculation"),
    ] = None
    """
    True when Lifecare shows a previous calculation
    """

    lifecare_checked: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="lifecareChecked"),
        pydantic.Field(
            alias="lifecareChecked",
            description="True when the Lifecare lookup succeeded. False means the answer is degraded (CM-only).",
        ),
    ] = None
    """
    True when the Lifecare lookup succeeded. False means the answer is degraded (CM-only).
    """

    has_co_applicant: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCoApplicant"),
        pydantic.Field(
            alias="hasCoApplicant", description="True when the request included a co-applicant (co-applicant)"
        ),
    ] = None
    """
    True when the request included a co-applicant (co-applicant)
    """

    reopenable_errand_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reopenableErrandId"),
        pydantic.Field(
            alias="reopenableErrandId",
            description="When reasonCode is RECENTLY_CLOSED: the id of the recently closed errand a caseworker can reopen (in Lifecare) and release. Null otherwise.",
        ),
    ] = None
    """
    When reasonCode is RECENTLY_CLOSED: the id of the recently closed errand a caseworker can reopen (in Lifecare) and release. Null otherwise.
    """

    closed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="closedAt"),
        pydantic.Field(
            alias="closedAt",
            description="When reasonCode is RECENTLY_CLOSED: when the reopenable errand was closed. Null otherwise.",
        ),
    ] = None
    """
    When reasonCode is RECENTLY_CLOSED: when the reopenable errand was closed. Null otherwise.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
