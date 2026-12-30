

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_metadata_scoring_info_st_expression_result import (
    AppsPeopleOzExternalMergedpeopleapiPersonMetadataScoringInfoStExpressionResult,
)


class AppsPeopleOzExternalMergedpeopleapiPersonMetadataScoringInfo(UniversalBaseModel):
    raw_match_quality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="rawMatchQualityScore"),
        pydantic.Field(
            alias="rawMatchQualityScore",
            description="Only populated on a SearchDirectoryPeople call, when results are scored. Contact people-directory-dev-team@ if you want to use this field.",
        ),
    ] = None
    """
    Only populated on a SearchDirectoryPeople call, when results are scored. Contact people-directory-dev-team@ if you want to use this field.
    """

    st_expression_results: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPersonMetadataScoringInfoStExpressionResult]],
        FieldMetadata(alias="stExpressionResults"),
        pydantic.Field(
            alias="stExpressionResults",
            description="Only populated on a SearchDirectoryPeople call that sends a request with StFieldSpecExpressions. - Used for linking indexed terms with query terms for go/better-name-matching - Name should be alphanumeric or underscores - Value should be an st expression following the syntax at go/stsyntax Contact people-directory-dev-team@ if you want to use this field.",
        ),
    ] = None
    """
    Only populated on a SearchDirectoryPeople call that sends a request with StFieldSpecExpressions. - Used for linking indexed terms with query terms for go/better-name-matching - Name should be alphanumeric or underscores - Value should be an st expression following the syntax at go/stsyntax Contact people-directory-dev-team@ if you want to use this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
