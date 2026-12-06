

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .costs_result_amount import CostsResultAmount


class UsageTimeBucketResultItem_OrganizationUsageCompletionsResult(UniversalBaseModel):
    object: typing.Literal["organization.usage.completions.result"] = "organization.usage.completions.result"
    input_tokens: int
    input_cached_tokens: typing.Optional[int] = None
    output_tokens: int
    input_audio_tokens: typing.Optional[int] = None
    output_audio_tokens: typing.Optional[int] = None
    num_model_requests: int
    project_id: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    api_key_id: typing.Optional[str] = None
    model: typing.Optional[str] = None
    batch: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UsageTimeBucketResultItem_OrganizationUsageEmbeddingsResult(UniversalBaseModel):
    object: typing.Literal["organization.usage.embeddings.result"] = "organization.usage.embeddings.result"
    input_tokens: int
    num_model_requests: int
    project_id: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    api_key_id: typing.Optional[str] = None
    model: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UsageTimeBucketResultItem_OrganizationUsageModerationsResult(UniversalBaseModel):
    object: typing.Literal["organization.usage.moderations.result"] = "organization.usage.moderations.result"
    input_tokens: int
    num_model_requests: int
    project_id: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    api_key_id: typing.Optional[str] = None
    model: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UsageTimeBucketResultItem_OrganizationUsageImagesResult(UniversalBaseModel):
    object: typing.Literal["organization.usage.images.result"] = "organization.usage.images.result"
    images: int
    num_model_requests: int
    source: typing.Optional[str] = None
    size: typing.Optional[str] = None
    project_id: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    api_key_id: typing.Optional[str] = None
    model: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UsageTimeBucketResultItem_OrganizationUsageAudioSpeechesResult(UniversalBaseModel):
    object: typing.Literal["organization.usage.audio_speeches.result"] = "organization.usage.audio_speeches.result"
    characters: int
    num_model_requests: int
    project_id: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    api_key_id: typing.Optional[str] = None
    model: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UsageTimeBucketResultItem_OrganizationUsageAudioTranscriptionsResult(UniversalBaseModel):
    object: typing.Literal["organization.usage.audio_transcriptions.result"] = (
        "organization.usage.audio_transcriptions.result"
    )
    seconds: int
    num_model_requests: int
    project_id: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    api_key_id: typing.Optional[str] = None
    model: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UsageTimeBucketResultItem_OrganizationUsageVectorStoresResult(UniversalBaseModel):
    object: typing.Literal["organization.usage.vector_stores.result"] = "organization.usage.vector_stores.result"
    usage_bytes: int
    project_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UsageTimeBucketResultItem_OrganizationUsageCodeInterpreterSessionsResult(UniversalBaseModel):
    object: typing.Literal["organization.usage.code_interpreter_sessions.result"] = (
        "organization.usage.code_interpreter_sessions.result"
    )
    num_sessions: int
    project_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UsageTimeBucketResultItem_OrganizationCostsResult(UniversalBaseModel):
    object: typing.Literal["organization.costs.result"] = "organization.costs.result"
    amount: typing.Optional[CostsResultAmount] = None
    line_item: typing.Optional[str] = None
    project_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


UsageTimeBucketResultItem = typing_extensions.Annotated[
    typing.Union[
        UsageTimeBucketResultItem_OrganizationUsageCompletionsResult,
        UsageTimeBucketResultItem_OrganizationUsageEmbeddingsResult,
        UsageTimeBucketResultItem_OrganizationUsageModerationsResult,
        UsageTimeBucketResultItem_OrganizationUsageImagesResult,
        UsageTimeBucketResultItem_OrganizationUsageAudioSpeechesResult,
        UsageTimeBucketResultItem_OrganizationUsageAudioTranscriptionsResult,
        UsageTimeBucketResultItem_OrganizationUsageVectorStoresResult,
        UsageTimeBucketResultItem_OrganizationUsageCodeInterpreterSessionsResult,
        UsageTimeBucketResultItem_OrganizationCostsResult,
    ],
    pydantic.Field(discriminator="object"),
]
