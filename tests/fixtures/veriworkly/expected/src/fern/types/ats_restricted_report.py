

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ats_restricted_report_verdict import AtsRestrictedReportVerdict
from .ats_restricted_report_version import AtsRestrictedReportVersion


class AtsRestrictedReport(UniversalBaseModel):
    """
    Returned instead of AtsFullReport when /ats/check is called anonymously. A diagnosis without
    the prescription: scores, a verdict, the single most serious problem and the single
    highest-impact fix stated in full, plus honest counts of everything withheld. No per-area
    rollup, no rule evidence, no keyword lists, and no recovered work history — the server never
    sends them, so there is nothing for a client to un-hide.
    """

    version: typing.Optional[AtsRestrictedReportVersion] = None
    restricted: typing.Optional[bool] = None
    readiness_score: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="readinessScore"), pydantic.Field(alias="readinessScore")
    ] = None
    job_match_score: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="jobMatchScore"), pydantic.Field(alias="jobMatchScore")
    ] = None
    verdict: typing.Optional[AtsRestrictedReportVerdict] = None
    top_fix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="topFix"),
        pydantic.Field(
            alias="topFix", description="The single highest-impact fix, in full. The rest of the list requires auth."
        ),
    ] = None
    """
    The single highest-impact fix, in full. The rest of the list requires auth.
    """

    primary_warning: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="primaryWarning"),
        pydantic.Field(
            alias="primaryWarning",
            description="The most serious parsing or formatting failure, phrased as the risk it creates. Structural\nfailures outrank heavier content ones here because a candidate cannot self-diagnose them:\na missing keyword is visible by reading the posting, a column layout that scrambles your\njob titles on extraction is not.",
        ),
    ] = None
    """
    The most serious parsing or formatting failure, phrased as the risk it creates. Structural
    failures outrank heavier content ones here because a candidate cannot self-diagnose them:
    a missing keyword is visible by reading the posting, a column layout that scrambles your
    job titles on extraction is not.
    """

    checks_passed: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="checksPassed"), pydantic.Field(alias="checksPassed")
    ] = None
    checks_total: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="checksTotal"), pydantic.Field(alias="checksTotal")
    ] = None
    matched_keyword_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="matchedKeywordCount"),
        pydantic.Field(
            alias="matchedKeywordCount",
            description="How many job-description terms the resume covers. The terms themselves require auth.",
        ),
    ] = None
    """
    How many job-description terms the resume covers. The terms themselves require auth.
    """

    missing_keyword_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="missingKeywordCount"),
        pydantic.Field(
            alias="missingKeywordCount",
            description="How many job-description terms the resume is missing. The terms themselves require auth.",
        ),
    ] = None
    """
    How many job-description terms the resume is missing. The terms themselves require auth.
    """

    parsed_role_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="parsedRoleCount"),
        pydantic.Field(
            alias="parsedRoleCount",
            description="How many work-history rows were recovered. The rows themselves require auth.",
        ),
    ] = None
    """
    How many work-history rows were recovered. The rows themselves require auth.
    """

    remaining_fix_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="remainingFixCount"),
        pydantic.Field(alias="remainingFixCount", description="Prioritised fixes beyond the one shown."),
    ] = None
    """
    Prioritised fixes beyond the one shown.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
