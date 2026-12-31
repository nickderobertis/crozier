

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ats_category_score import AtsCategoryScore
from .ats_full_report_verdict import AtsFullReportVerdict
from .ats_full_report_version import AtsFullReportVersion
from .ats_parsed_resume import AtsParsedResume
from .ats_rule_result import AtsRuleResult


class AtsFullReport(UniversalBaseModel):
    """
    Full deterministic report — every rule's evidence, all matched/missing keywords, all prioritized fixes. Requires an authenticated caller.
    """

    version: typing.Optional[AtsFullReportVersion] = None
    restricted: typing.Optional[bool] = None
    verdict: typing.Optional[AtsFullReportVerdict] = None
    readiness_score: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="readinessScore"), pydantic.Field(alias="readinessScore")
    ] = None
    job_match_score: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="jobMatchScore"), pydantic.Field(alias="jobMatchScore")
    ] = None
    matched_keywords: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="matchedKeywords"),
        pydantic.Field(alias="matchedKeywords"),
    ] = None
    missing_keywords: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="missingKeywords"),
        pydantic.Field(alias="missingKeywords"),
    ] = None
    parsing_warnings: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="parsingWarnings"),
        pydantic.Field(alias="parsingWarnings"),
    ] = None
    strengths: typing.Optional[typing.List[str]] = None
    failed_checks: typing_extensions.Annotated[
        typing.Optional[typing.List[AtsRuleResult]],
        FieldMetadata(alias="failedChecks"),
        pydantic.Field(alias="failedChecks"),
    ] = None
    prioritized_fixes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="prioritizedFixes"),
        pydantic.Field(alias="prioritizedFixes"),
    ] = None
    rules: typing.Optional[typing.List[AtsRuleResult]] = None
    categories: typing.Optional[typing.List[AtsCategoryScore]] = None
    checks_passed: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="checksPassed"),
        pydantic.Field(alias="checksPassed", description="Number of deterministic rules the resume passed."),
    ] = None
    """
    Number of deterministic rules the resume passed.
    """

    checks_total: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="checksTotal"),
        pydantic.Field(alias="checksTotal", description="Total number of deterministic rules evaluated."),
    ] = None
    """
    Total number of deterministic rules evaluated.
    """

    word_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="wordCount"),
        pydantic.Field(alias="wordCount", description="Words counted in the extracted resume text."),
    ] = None
    """
    Words counted in the extracted resume text.
    """

    parsed: typing.Optional[AtsParsedResume] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
