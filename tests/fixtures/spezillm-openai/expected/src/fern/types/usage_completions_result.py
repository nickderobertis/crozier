

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UsageCompletionsResult(UniversalBaseModel):
    """
    The aggregated completions usage details of the specific time bucket.
    """

    input_tokens: int = pydantic.Field()
    """
    The aggregated number of text input tokens used, including cached tokens. For customers subscribe to scale tier, this includes scale tier tokens.
    """

    input_cached_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The aggregated number of text input tokens that has been cached from previous requests. For customers subscribe to scale tier, this includes scale tier tokens.
    """

    output_tokens: int = pydantic.Field()
    """
    The aggregated number of text output tokens used. For customers subscribe to scale tier, this includes scale tier tokens.
    """

    input_audio_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The aggregated number of audio input tokens used, including cached tokens.
    """

    output_audio_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The aggregated number of audio output tokens used.
    """

    num_model_requests: int = pydantic.Field()
    """
    The count of requests made to the model.
    """

    project_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    When `group_by=project_id`, this field provides the project ID of the grouped usage result.
    """

    user_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    When `group_by=user_id`, this field provides the user ID of the grouped usage result.
    """

    api_key_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    When `group_by=api_key_id`, this field provides the API key ID of the grouped usage result.
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    When `group_by=model`, this field provides the model name of the grouped usage result.
    """

    batch: typing.Optional[bool] = pydantic.Field(default=None)
    """
    When `group_by=batch`, this field tells whether the grouped usage result is batch or not.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
