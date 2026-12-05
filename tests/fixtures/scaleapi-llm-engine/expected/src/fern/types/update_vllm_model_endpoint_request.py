

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .callback_auth import CallbackAuth
from .gpu_type import GpuType
from .llm_source import LlmSource
from .quantization import Quantization
from .update_vllm_model_endpoint_request_cpus import UpdateVllmModelEndpointRequestCpus
from .update_vllm_model_endpoint_request_memory import UpdateVllmModelEndpointRequestMemory
from .update_vllm_model_endpoint_request_storage import UpdateVllmModelEndpointRequestStorage


class UpdateVllmModelEndpointRequest(UniversalBaseModel):
    quantize: typing.Optional[Quantization] = None
    checkpoint_path: typing.Optional[str] = None
    post_inference_hooks: typing.Optional[typing.List[str]] = None
    cpus: typing.Optional[UpdateVllmModelEndpointRequestCpus] = None
    gpus: typing.Optional[int] = None
    memory: typing.Optional[UpdateVllmModelEndpointRequestMemory] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[UpdateVllmModelEndpointRequestStorage] = None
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
    max_gpu_memory_utilization: typing.Optional[float] = pydantic.Field(default=None)
    """
    Maximum GPU memory utilization for the batch inference. Default to 90%. Deprecated in favor of specifying this in VLLMModelConfig
    """

    attention_backend: typing.Optional[str] = pydantic.Field(default=None)
    """
    Attention backend to use for vLLM. Default to None.
    """

    max_model_len: typing.Optional[int] = pydantic.Field(default=None)
    """
    Model context length, If unspecified, will be automatically derived from the model config
    """

    max_num_seqs: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of sequences per iteration
    """

    enforce_eager: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Always use eager-mode PyTorch. If False, will use eager mode and CUDA graph in hybrid for maximal perforamnce and flexibility
    """

    trust_remote_code: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to trust remote code from Hugging face hub. This is only applicable to models whose code is not supported natively by the transformers library (e.g. deepseek). Default to False.
    """

    pipeline_parallel_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of pipeline stages. Default to None.
    """

    tensor_parallel_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of tensor parallel replicas. Default to None.
    """

    quantization: typing.Optional[str] = pydantic.Field(default=None)
    """
    Method used to quantize the weights. If None, we first check the `quantization_config` attribute in the model config file. If that is None, we assume the model weights are not quantized and use `dtype` to determine the data type of the weights.
    """

    disable_log_requests: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Disable logging requests. Default to None.
    """

    chat_template: typing.Optional[str] = pydantic.Field(default=None)
    """
    A Jinja template to use for this endpoint. If not provided, will use the chat template from the checkpoint
    """

    tool_call_parser: typing.Optional[str] = pydantic.Field(default=None)
    """
    Tool call parser
    """

    enable_auto_tool_choice: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable auto tool choice
    """

    load_format: typing.Optional[str] = pydantic.Field(default=None)
    """
    The format of the model weights to load.
    
    * "auto" will try to load the weights in the safetensors format and fall back to the pytorch bin format if safetensors format is not available.
    * "pt" will load the weights in the pytorch bin format.
    * "safetensors" will load the weights in the safetensors format.
    * "npcache" will load the weights in pytorch format and store a numpy cache to speed up the loading.
    * "dummy" will initialize the weights with random values, which is mainly for profiling.
    * "tensorizer" will load the weights using tensorizer from CoreWeave. See the Tensorize vLLM Model script in the Examples section for more information.
    * "bitsandbytes" will load the weights using bitsandbytes quantization.
    """

    config_format: typing.Optional[str] = pydantic.Field(default=None)
    """
    The config format which shall be loaded.  Defaults to 'auto' which defaults to 'hf'.
    """

    tokenizer_mode: typing.Optional[str] = pydantic.Field(default=None)
    """
    Tokenizer mode. 'auto' will use the fast tokenizer ifavailable, 'slow' will always use the slow tokenizer, and'mistral' will always use the tokenizer from `mistral_common`.
    """

    limit_mm_per_prompt: typing.Optional[str] = pydantic.Field(default=None)
    """
    Maximum number of data instances per modality per prompt. Only applicable for multimodal models.
    """

    max_num_batched_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of batched tokens per iteration
    """

    tokenizer: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name or path of the huggingface tokenizer to use.
    """

    dtype: typing.Optional[str] = pydantic.Field(default=None)
    """
    Data type for model weights and activations. The 'auto' option will use FP16 precision for FP32 and FP16 models, and BF16 precision for BF16 models.
    """

    seed: typing.Optional[int] = pydantic.Field(default=None)
    """
    Random seed for reproducibility.
    """

    revision: typing.Optional[str] = pydantic.Field(default=None)
    """
    The specific model version to use. It can be a branch name, a tag name, or a commit id. If unspecified, will use the default version.
    """

    code_revision: typing.Optional[str] = pydantic.Field(default=None)
    """
    The specific revision to use for the model code on Hugging Face Hub. It can be a branch name, a tag name, or a commit id. If unspecified, will use the default version.
    """

    rope_scaling: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Dictionary containing the scaling configuration for the RoPE embeddings. When using this flag, don't update `max_position_embeddings` to the expected new maximum.
    """

    tokenizer_revision: typing.Optional[str] = pydantic.Field(default=None)
    """
    The specific tokenizer version to use. It can be a branch name, a tag name, or a commit id. If unspecified, will use the default version.
    """

    quantization_param_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    Path to JSON file containing scaling factors. Used to load KV cache scaling factors into the model when KV cache type is FP8_E4M3 on ROCm (AMD GPU). In the future these will also be used to load activation and weight scaling factors when the model dtype is FP8_E4M3 on ROCm.
    """

    max_seq_len_to_capture: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum sequence len covered by CUDA graphs. When a sequence has context length larger than this, we fall back to eager mode. Additionally for encoder-decoder models, if the sequence length of the encoder input is larger than this, we fall back to the eager mode.
    """

    disable_sliding_window: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to disable sliding window. If True, we will disable the sliding window functionality of the model. If the model does not support sliding window, this argument is ignored.
    """

    skip_tokenizer_init: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, skip initialization of tokenizer and detokenizer.
    """

    served_model_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The model name used in metrics tag `model_name`, matches the model name exposed via the APIs. If multiple model names provided, the first name will be used. If not specified, the model name will be the same as `model`.
    """

    override_neuron_config: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Initialize non default neuron config or override default neuron config that are specific to Neuron devices, this argument will be used to configure the neuron config that can not be gathered from the vllm arguments.
    """

    mm_processor_kwargs: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Arguments to be forwarded to the model's processor for multi-modal data, e.g., image processor.
    """

    block_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Size of a cache block in number of tokens.
    """

    gpu_memory_utilization: typing.Optional[float] = pydantic.Field(default=None)
    """
    Fraction of GPU memory to use for the vLLM execution.
    """

    swap_space: typing.Optional[float] = pydantic.Field(default=None)
    """
    Size of the CPU swap space per GPU (in GiB).
    """

    cache_dtype: typing.Optional[str] = pydantic.Field(default=None)
    """
    Data type for kv cache storage.
    """

    num_gpu_blocks_override: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of GPU blocks to use. This overrides the profiled num_gpu_blocks if specified. Does nothing if None.
    """

    enable_prefix_caching: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enables automatic prefix caching.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
