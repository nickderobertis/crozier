

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_request_assistant_message import ChatCompletionRequestAssistantMessage
from .fine_tune_preference_request_input_input import FineTunePreferenceRequestInputInput


class FineTunePreferenceRequestInput(UniversalBaseModel):
    """
    The per-line training example of a fine-tuning input file for chat models using the dpo method.
    """

    input: typing.Optional[FineTunePreferenceRequestInputInput] = None
    preferred_completion: typing.Optional[typing.List[ChatCompletionRequestAssistantMessage]] = pydantic.Field(
        default=None
    )
    """
    The preferred completion message for the output.
    """

    non_preferred_completion: typing.Optional[typing.List[ChatCompletionRequestAssistantMessage]] = pydantic.Field(
        default=None
    )
    """
    The non-preferred completion message for the output.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
