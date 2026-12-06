

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UsageAudioTranscriptionsResult(UniversalBaseModel):
    """
    The aggregated audio transcriptions usage details of the specific time bucket.
    """

    seconds: int = pydantic.Field()
    """
    The number of seconds processed.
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
