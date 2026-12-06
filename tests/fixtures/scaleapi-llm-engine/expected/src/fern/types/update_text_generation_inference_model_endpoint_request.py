

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .callback_auth import CallbackAuth
from .gpu_type import GpuType
from .llm_source import LlmSource
from .quantization import Quantization
from .update_text_generation_inference_model_endpoint_request_cpus import (
    UpdateTextGenerationInferenceModelEndpointRequestCpus,
)
from .update_text_generation_inference_model_endpoint_request_memory import (
    UpdateTextGenerationInferenceModelEndpointRequestMemory,
)
from .update_text_generation_inference_model_endpoint_request_storage import (
    UpdateTextGenerationInferenceModelEndpointRequestStorage,
)


class UpdateTextGenerationInferenceModelEndpointRequest(UniversalBaseModel):
    quantize: typing.Optional[Quantization] = None
    checkpoint_path: typing.Optional[str] = None
    post_inference_hooks: typing.Optional[typing.List[str]] = None
    cpus: typing.Optional[UpdateTextGenerationInferenceModelEndpointRequestCpus] = None
    gpus: typing.Optional[int] = None
    memory: typing.Optional[UpdateTextGenerationInferenceModelEndpointRequestMemory] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[UpdateTextGenerationInferenceModelEndpointRequestStorage] = None
    nodes_per_worker: typing.Optional[int] = None
    optimize_costs: typing.Optional[bool] = None
    prewarm: typing.Optional[bool] = None
    high_priority: typing.Optional[bool] = None
    billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = None
    default_callback_url: typing.Optional[str] = None
    default_callback_auth: typing.Optional[CallbackAuth] = None
    public_inference: typing.Optional[bool] = None
    task_expires_seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    For async endpoints, how long a task can wait in queue before expiring (in seconds).
    """

    chat_template_override: typing.Optional[str] = pydantic.Field(default=None)
    """
    A Jinja template to use for this endpoint. If not provided, will use the chat template from the checkpoint
    """

    enable_startup_metrics: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable startup metrics collection via OpenTelemetry. When enabled, emits traces and metrics for download, Python init, and vLLM init phases.
    """

    queue_message_timeout_seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    For async endpoints, the queue message visibility/lock timeout in seconds. Controls how long a worker has to process a message before it becomes visible again (SQS VisibilityTimeout / ASB lock_duration). Note: Azure Service Bus has a maximum of 300 seconds; values above this will be clamped.
    """

    model_name: typing.Optional[str] = None
    source: typing.Optional[LlmSource] = None
    inference_framework_image_tag: typing.Optional[str] = None
    num_shards: typing.Optional[int] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    force_bundle_recreation: typing.Optional[bool] = None
    min_workers: typing.Optional[int] = None
    max_workers: typing.Optional[int] = None
    per_worker: typing.Optional[int] = None
    labels: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
