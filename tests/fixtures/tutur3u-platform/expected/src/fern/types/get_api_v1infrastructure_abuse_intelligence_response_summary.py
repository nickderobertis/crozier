

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GetApiV1InfrastructureAbuseIntelligenceResponseSummary(UniversalBaseModel):
    active_override_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="activeOverrideCount"), pydantic.Field(alias="activeOverrideCount")
    ]
    challenge_pass_rate: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="challengePassRate"), pydantic.Field(alias="challengePassRate")
    ] = None
    recent_signal_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="recentSignalCount"), pydantic.Field(alias="recentSignalCount")
    ]
    restricted_subject_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="restrictedSubjectCount"), pydantic.Field(alias="restrictedSubjectCount")
    ]
    tier_counts: typing_extensions.Annotated[
        typing.Dict[str, int], FieldMetadata(alias="tierCounts"), pydantic.Field(alias="tierCounts")
    ]
    total_subject_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="totalSubjectCount"), pydantic.Field(alias="totalSubjectCount")
    ]
    trusted_subject_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="trustedSubjectCount"), pydantic.Field(alias="trustedSubjectCount")
    ]
    watched_subject_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="watchedSubjectCount"), pydantic.Field(alias="watchedSubjectCount")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
