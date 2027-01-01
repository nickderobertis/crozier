

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .get_api_v1infrastructure_abuse_intelligence_response_summary import (
    GetApiV1InfrastructureAbuseIntelligenceResponseSummary,
)


class GetApiV1InfrastructureAbuseIntelligenceResponse(UniversalBaseModel):
    challenges: typing.List[typing.Dict[str, typing.Any]]
    overrides: typing.List[typing.Dict[str, typing.Any]]
    signals: typing.List[typing.Dict[str, typing.Any]]
    subjects: typing.List[typing.Dict[str, typing.Any]]
    summary: GetApiV1InfrastructureAbuseIntelligenceResponseSummary
    top_risky_subjects: typing_extensions.Annotated[
        typing.List[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="topRiskySubjects"),
        pydantic.Field(alias="topRiskySubjects"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
