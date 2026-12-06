

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_model_endpoint_v1response import GetModelEndpointV1Response
from .llm_inference_framework import LlmInferenceFramework
from .llm_source import LlmSource
from .model_endpoint_status import ModelEndpointStatus
from .quantization import Quantization


class GetLlmModelEndpointV1Response(UniversalBaseModel):
    id: str
    name: str
    model_name: str
    source: LlmSource
    status: ModelEndpointStatus
    inference_framework: LlmInferenceFramework
    inference_framework_image_tag: typing.Optional[str] = None
    num_shards: typing.Optional[int] = None
    quantize: typing.Optional[Quantization] = None
    checkpoint_path: typing.Optional[str] = None
    chat_template_override: typing.Optional[str] = pydantic.Field(default=None)
    """
    A Jinja template to use for this endpoint. If not provided, will use the chat template from the checkpoint
    """

    task_expires_seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    For async endpoints, how long a task can wait in queue before expiring (in seconds).
    """

    queue_message_timeout_seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    For async endpoints, the queue message visibility/lock timeout in seconds (SQS VisibilityTimeout / ASB lock_duration). Note: Azure Service Bus has a maximum of 300 seconds; values above this will be clamped.
    """

    spec: typing.Optional[GetModelEndpointV1Response] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
