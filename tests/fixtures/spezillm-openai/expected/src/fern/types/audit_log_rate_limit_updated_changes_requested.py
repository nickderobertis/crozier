

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AuditLogRateLimitUpdatedChangesRequested(UniversalBaseModel):
    """
    The payload used to update the rate limits.
    """

    max_requests_per1minute: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max_requests_per_1_minute"),
        pydantic.Field(alias="max_requests_per_1_minute", description="The maximum requests per minute."),
    ] = None
    """
    The maximum requests per minute.
    """

    max_tokens_per1minute: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max_tokens_per_1_minute"),
        pydantic.Field(alias="max_tokens_per_1_minute", description="The maximum tokens per minute."),
    ] = None
    """
    The maximum tokens per minute.
    """

    max_images_per1minute: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max_images_per_1_minute"),
        pydantic.Field(
            alias="max_images_per_1_minute",
            description="The maximum images per minute. Only relevant for certain models.",
        ),
    ] = None
    """
    The maximum images per minute. Only relevant for certain models.
    """

    max_audio_megabytes_per1minute: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max_audio_megabytes_per_1_minute"),
        pydantic.Field(
            alias="max_audio_megabytes_per_1_minute",
            description="The maximum audio megabytes per minute. Only relevant for certain models.",
        ),
    ] = None
    """
    The maximum audio megabytes per minute. Only relevant for certain models.
    """

    max_requests_per1day: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max_requests_per_1_day"),
        pydantic.Field(
            alias="max_requests_per_1_day",
            description="The maximum requests per day. Only relevant for certain models.",
        ),
    ] = None
    """
    The maximum requests per day. Only relevant for certain models.
    """

    batch1day_max_input_tokens: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="batch_1_day_max_input_tokens"),
        pydantic.Field(
            alias="batch_1_day_max_input_tokens",
            description="The maximum batch input tokens per day. Only relevant for certain models.",
        ),
    ] = None
    """
    The maximum batch input tokens per day. Only relevant for certain models.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
