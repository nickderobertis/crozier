

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .project_rate_limit_object import ProjectRateLimitObject


class ProjectRateLimit(UniversalBaseModel):
    """
    Represents a project rate limit config.
    """

    object: ProjectRateLimitObject = pydantic.Field()
    """
    The object type, which is always `project.rate_limit`
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints.
    """

    model: str = pydantic.Field()
    """
    The model this rate limit applies to.
    """

    max_requests_per1minute: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="max_requests_per_1_minute"),
        pydantic.Field(alias="max_requests_per_1_minute", description="The maximum requests per minute."),
    ]
    """
    The maximum requests per minute.
    """

    max_tokens_per1minute: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="max_tokens_per_1_minute"),
        pydantic.Field(alias="max_tokens_per_1_minute", description="The maximum tokens per minute."),
    ]
    """
    The maximum tokens per minute.
    """

    max_images_per1minute: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max_images_per_1_minute"),
        pydantic.Field(
            alias="max_images_per_1_minute",
            description="The maximum images per minute. Only present for relevant models.",
        ),
    ] = None
    """
    The maximum images per minute. Only present for relevant models.
    """

    max_audio_megabytes_per1minute: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max_audio_megabytes_per_1_minute"),
        pydantic.Field(
            alias="max_audio_megabytes_per_1_minute",
            description="The maximum audio megabytes per minute. Only present for relevant models.",
        ),
    ] = None
    """
    The maximum audio megabytes per minute. Only present for relevant models.
    """

    max_requests_per1day: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max_requests_per_1_day"),
        pydantic.Field(
            alias="max_requests_per_1_day",
            description="The maximum requests per day. Only present for relevant models.",
        ),
    ] = None
    """
    The maximum requests per day. Only present for relevant models.
    """

    batch1day_max_input_tokens: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="batch_1_day_max_input_tokens"),
        pydantic.Field(
            alias="batch_1_day_max_input_tokens",
            description="The maximum batch input tokens per day. Only present for relevant models.",
        ),
    ] = None
    """
    The maximum batch input tokens per day. Only present for relevant models.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
