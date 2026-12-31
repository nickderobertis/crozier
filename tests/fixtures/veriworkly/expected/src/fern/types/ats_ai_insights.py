

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AtsAiInsights(UniversalBaseModel):
    """
    Null when the AI step was skipped (e.g. `/check`, which never calls AI).
    """

    explanation: typing.Optional[str] = None
    missing_evidence: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="missingEvidence"),
        pydantic.Field(alias="missingEvidence"),
    ] = None
    keyword_opportunities: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="keywordOpportunities"),
        pydantic.Field(alias="keywordOpportunities"),
    ] = None
    recommended_improvements: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="recommendedImprovements"),
        pydantic.Field(alias="recommendedImprovements"),
    ] = None
    priority_order: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="priorityOrder"), pydantic.Field(alias="priorityOrder")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
