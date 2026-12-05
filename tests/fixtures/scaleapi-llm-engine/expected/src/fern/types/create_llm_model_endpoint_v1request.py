

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .callback_auth import CallbackAuth
from .create_deep_speed_model_endpoint_request_cpus import CreateDeepSpeedModelEndpointRequestCpus
from .create_deep_speed_model_endpoint_request_memory import CreateDeepSpeedModelEndpointRequestMemory
from .create_deep_speed_model_endpoint_request_storage import CreateDeepSpeedModelEndpointRequestStorage
from .create_light_llm_model_endpoint_request_cpus import CreateLightLlmModelEndpointRequestCpus
from .create_light_llm_model_endpoint_request_memory import CreateLightLlmModelEndpointRequestMemory
from .create_light_llm_model_endpoint_request_storage import CreateLightLlmModelEndpointRequestStorage
from .create_sg_lang_model_endpoint_request_cpus import CreateSgLangModelEndpointRequestCpus
from .create_sg_lang_model_endpoint_request_memory import CreateSgLangModelEndpointRequestMemory
from .create_sg_lang_model_endpoint_request_storage import CreateSgLangModelEndpointRequestStorage
from .create_tensor_rtllm_model_endpoint_request_cpus import CreateTensorRtllmModelEndpointRequestCpus
from .create_tensor_rtllm_model_endpoint_request_memory import CreateTensorRtllmModelEndpointRequestMemory
from .create_tensor_rtllm_model_endpoint_request_storage import CreateTensorRtllmModelEndpointRequestStorage
from .create_text_generation_inference_model_endpoint_request_cpus import (
    CreateTextGenerationInferenceModelEndpointRequestCpus,
)
from .create_text_generation_inference_model_endpoint_request_memory import (
    CreateTextGenerationInferenceModelEndpointRequestMemory,
)
from .create_text_generation_inference_model_endpoint_request_storage import (
    CreateTextGenerationInferenceModelEndpointRequestStorage,
)
from .create_vllm_model_endpoint_request_cpus import CreateVllmModelEndpointRequestCpus
from .create_vllm_model_endpoint_request_memory import CreateVllmModelEndpointRequestMemory
from .create_vllm_model_endpoint_request_storage import CreateVllmModelEndpointRequestStorage
from .gpu_type import GpuType
from .llm_source import LlmSource
from .model_endpoint_type import ModelEndpointType
from .quantization import Quantization


class CreateLlmModelEndpointV1Request_Vllm(UniversalBaseModel):
    inference_framework: typing.Literal["vllm"] = "vllm"
    quantize: typing.Optional[Quantization] = None
    checkpoint_path: typing.Optional[str] = None
    post_inference_hooks: typing.Optional[typing.List[str]] = None
    cpus: typing.Optional[CreateVllmModelEndpointRequestCpus] = None
    gpus: typing.Optional[int] = None
    memory: typing.Optional[CreateVllmModelEndpointRequestMemory] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[CreateVllmModelEndpointRequestStorage] = None
    nodes_per_worker: typing.Optional[int] = None
    optimize_costs: typing.Optional[bool] = None
    prewarm: typing.Optional[bool] = None
    high_priority: typing.Optional[bool] = None
    billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = None
    default_callback_url: typing.Optional[str] = None
    default_callback_auth: typing.Optional[CallbackAuth] = None
    public_inference: typing.Optional[bool] = None
    task_expires_seconds: typing.Optional[int] = None
    chat_template_override: typing.Optional[str] = None
    enable_startup_metrics: typing.Optional[bool] = None
    queue_message_timeout_seconds: typing.Optional[int] = None
    name: str
    model_name: str
    metadata: typing.Dict[str, typing.Any]
    min_workers: int
    max_workers: int
    per_worker: int
    labels: typing.Dict[str, str]
    source: typing.Optional[LlmSource] = None
    inference_framework_image_tag: typing.Optional[str] = None
    num_shards: typing.Optional[int] = None
    endpoint_type: typing.Optional[ModelEndpointType] = None
    max_gpu_memory_utilization: typing.Optional[float] = None
    attention_backend: typing.Optional[str] = None
    max_model_len: typing.Optional[int] = None
    max_num_seqs: typing.Optional[int] = None
    enforce_eager: typing.Optional[bool] = None
    trust_remote_code: typing.Optional[bool] = None
    pipeline_parallel_size: typing.Optional[int] = None
    tensor_parallel_size: typing.Optional[int] = None
    quantization: typing.Optional[str] = None
    disable_log_requests: typing.Optional[bool] = None
    chat_template: typing.Optional[str] = None
    tool_call_parser: typing.Optional[str] = None
    enable_auto_tool_choice: typing.Optional[bool] = None
    load_format: typing.Optional[str] = None
    config_format: typing.Optional[str] = None
    tokenizer_mode: typing.Optional[str] = None
    limit_mm_per_prompt: typing.Optional[str] = None
    max_num_batched_tokens: typing.Optional[int] = None
    tokenizer: typing.Optional[str] = None
    dtype: typing.Optional[str] = None
    seed: typing.Optional[int] = None
    revision: typing.Optional[str] = None
    code_revision: typing.Optional[str] = None
    rope_scaling: typing.Optional[typing.Dict[str, typing.Any]] = None
    tokenizer_revision: typing.Optional[str] = None
    quantization_param_path: typing.Optional[str] = None
    max_seq_len_to_capture: typing.Optional[int] = None
    disable_sliding_window: typing.Optional[bool] = None
    skip_tokenizer_init: typing.Optional[bool] = None
    served_model_name: typing.Optional[str] = None
    override_neuron_config: typing.Optional[typing.Dict[str, typing.Any]] = None
    mm_processor_kwargs: typing.Optional[typing.Dict[str, typing.Any]] = None
    block_size: typing.Optional[int] = None
    gpu_memory_utilization: typing.Optional[float] = None
    swap_space: typing.Optional[float] = None
    cache_dtype: typing.Optional[str] = None
    num_gpu_blocks_override: typing.Optional[int] = None
    enable_prefix_caching: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateLlmModelEndpointV1Request_Sglang(UniversalBaseModel):
    inference_framework: typing.Literal["sglang"] = "sglang"
    quantize: typing.Optional[Quantization] = None
    checkpoint_path: typing.Optional[str] = None
    post_inference_hooks: typing.Optional[typing.List[str]] = None
    cpus: typing.Optional[CreateSgLangModelEndpointRequestCpus] = None
    gpus: typing.Optional[int] = None
    memory: typing.Optional[CreateSgLangModelEndpointRequestMemory] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[CreateSgLangModelEndpointRequestStorage] = None
    nodes_per_worker: typing.Optional[int] = None
    optimize_costs: typing.Optional[bool] = None
    prewarm: typing.Optional[bool] = None
    high_priority: typing.Optional[bool] = None
    billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = None
    default_callback_url: typing.Optional[str] = None
    default_callback_auth: typing.Optional[CallbackAuth] = None
    public_inference: typing.Optional[bool] = None
    task_expires_seconds: typing.Optional[int] = None
    chat_template_override: typing.Optional[str] = None
    enable_startup_metrics: typing.Optional[bool] = None
    queue_message_timeout_seconds: typing.Optional[int] = None
    name: str
    model_name: str
    metadata: typing.Dict[str, typing.Any]
    min_workers: int
    max_workers: int
    per_worker: int
    labels: typing.Dict[str, str]
    source: typing.Optional[LlmSource] = None
    inference_framework_image_tag: typing.Optional[str] = None
    num_shards: typing.Optional[int] = None
    endpoint_type: typing.Optional[ModelEndpointType] = None
    trust_remote_code: typing.Optional[bool] = None
    tp_size: typing.Optional[int] = None
    skip_tokenizer_init: typing.Optional[bool] = None
    load_format: typing.Optional[str] = None
    dtype: typing.Optional[str] = None
    kv_cache_dtype: typing.Optional[str] = None
    quantization_param_path: typing.Optional[str] = None
    quantization: typing.Optional[str] = None
    context_length: typing.Optional[int] = None
    device: typing.Optional[str] = None
    served_model_name: typing.Optional[str] = None
    chat_template: typing.Optional[str] = None
    is_embedding: typing.Optional[bool] = None
    revision: typing.Optional[str] = None
    mem_fraction_static: typing.Optional[float] = None
    max_running_requests: typing.Optional[int] = None
    max_total_tokens: typing.Optional[int] = None
    chunked_prefill_size: typing.Optional[int] = None
    max_prefill_tokens: typing.Optional[int] = None
    schedule_policy: typing.Optional[str] = None
    schedule_conservativeness: typing.Optional[float] = None
    cpu_offload_gb: typing.Optional[int] = None
    prefill_only_one_req: typing.Optional[bool] = None
    stream_interval: typing.Optional[int] = None
    random_seed: typing.Optional[int] = None
    constrained_json_whitespace_pattern: typing.Optional[str] = None
    watchdog_timeout: typing.Optional[float] = None
    download_dir: typing.Optional[str] = None
    base_gpu_id: typing.Optional[int] = None
    log_level: typing.Optional[str] = None
    log_level_http: typing.Optional[str] = None
    log_requests: typing.Optional[bool] = None
    show_time_cost: typing.Optional[bool] = None
    enable_metrics: typing.Optional[bool] = None
    decode_log_interval: typing.Optional[int] = None
    api_key: typing.Optional[str] = None
    file_storage_pth: typing.Optional[str] = None
    enable_cache_report: typing.Optional[bool] = None
    data_parallel_size: typing.Optional[int] = None
    load_balance_method: typing.Optional[str] = None
    expert_parallel_size: typing.Optional[int] = None
    dist_init_addr: typing.Optional[str] = None
    nnodes: typing.Optional[int] = None
    node_rank: typing.Optional[int] = None
    json_model_override_args: typing.Optional[str] = None
    lora_paths: typing.Optional[typing.List[str]] = None
    max_loras_per_batch: typing.Optional[int] = None
    attention_backend: typing.Optional[str] = None
    sampling_backend: typing.Optional[str] = None
    grammar_backend: typing.Optional[str] = None
    speculative_algorithm: typing.Optional[str] = None
    speculative_draft_model_path: typing.Optional[str] = None
    speculative_num_steps: typing.Optional[int] = None
    speculative_num_draft_tokens: typing.Optional[int] = None
    speculative_eagle_topk: typing.Optional[int] = None
    enable_double_sparsity: typing.Optional[bool] = None
    ds_channel_config_path: typing.Optional[str] = None
    ds_heavy_channel_num: typing.Optional[int] = None
    ds_heavy_token_num: typing.Optional[int] = None
    ds_heavy_channel_type: typing.Optional[str] = None
    ds_sparse_decode_threshold: typing.Optional[int] = None
    disable_radix_cache: typing.Optional[bool] = None
    disable_jump_forward: typing.Optional[bool] = None
    disable_cuda_graph: typing.Optional[bool] = None
    disable_cuda_graph_padding: typing.Optional[bool] = None
    disable_outlines_disk_cache: typing.Optional[bool] = None
    disable_custom_all_reduce: typing.Optional[bool] = None
    disable_mla: typing.Optional[bool] = None
    disable_overlap_schedule: typing.Optional[bool] = None
    enable_mixed_chunk: typing.Optional[bool] = None
    enable_dp_attention: typing.Optional[bool] = None
    enable_ep_moe: typing.Optional[bool] = None
    enable_torch_compile: typing.Optional[bool] = None
    torch_compile_max_bs: typing.Optional[int] = None
    cuda_graph_max_bs: typing.Optional[int] = None
    cuda_graph_bs: typing.Optional[typing.List[int]] = None
    torchao_config: typing.Optional[str] = None
    enable_nan_detection: typing.Optional[bool] = None
    enable_p2p_check: typing.Optional[bool] = None
    triton_attention_reduce_in_fp32: typing.Optional[bool] = None
    triton_attention_num_kv_splits: typing.Optional[int] = None
    num_continuous_decode_steps: typing.Optional[int] = None
    delete_ckpt_after_loading: typing.Optional[bool] = None
    enable_memory_saver: typing.Optional[bool] = None
    allow_auto_truncate: typing.Optional[bool] = None
    enable_custom_logit_processor: typing.Optional[bool] = None
    tool_call_parser: typing.Optional[str] = None
    huggingface_repo: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateLlmModelEndpointV1Request_Deepspeed(UniversalBaseModel):
    inference_framework: typing.Literal["deepspeed"] = "deepspeed"
    quantize: typing.Optional[Quantization] = None
    checkpoint_path: typing.Optional[str] = None
    post_inference_hooks: typing.Optional[typing.List[str]] = None
    cpus: typing.Optional[CreateDeepSpeedModelEndpointRequestCpus] = None
    gpus: typing.Optional[int] = None
    memory: typing.Optional[CreateDeepSpeedModelEndpointRequestMemory] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[CreateDeepSpeedModelEndpointRequestStorage] = None
    nodes_per_worker: typing.Optional[int] = None
    optimize_costs: typing.Optional[bool] = None
    prewarm: typing.Optional[bool] = None
    high_priority: typing.Optional[bool] = None
    billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = None
    default_callback_url: typing.Optional[str] = None
    default_callback_auth: typing.Optional[CallbackAuth] = None
    public_inference: typing.Optional[bool] = None
    task_expires_seconds: typing.Optional[int] = None
    chat_template_override: typing.Optional[str] = None
    enable_startup_metrics: typing.Optional[bool] = None
    queue_message_timeout_seconds: typing.Optional[int] = None
    name: str
    model_name: str
    metadata: typing.Dict[str, typing.Any]
    min_workers: int
    max_workers: int
    per_worker: int
    labels: typing.Dict[str, str]
    source: typing.Optional[LlmSource] = None
    inference_framework_image_tag: typing.Optional[str] = None
    num_shards: typing.Optional[int] = None
    endpoint_type: typing.Optional[ModelEndpointType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateLlmModelEndpointV1Request_TextGenerationInference(UniversalBaseModel):
    inference_framework: typing.Literal["text_generation_inference"] = "text_generation_inference"
    quantize: typing.Optional[Quantization] = None
    checkpoint_path: typing.Optional[str] = None
    post_inference_hooks: typing.Optional[typing.List[str]] = None
    cpus: typing.Optional[CreateTextGenerationInferenceModelEndpointRequestCpus] = None
    gpus: typing.Optional[int] = None
    memory: typing.Optional[CreateTextGenerationInferenceModelEndpointRequestMemory] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[CreateTextGenerationInferenceModelEndpointRequestStorage] = None
    nodes_per_worker: typing.Optional[int] = None
    optimize_costs: typing.Optional[bool] = None
    prewarm: typing.Optional[bool] = None
    high_priority: typing.Optional[bool] = None
    billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = None
    default_callback_url: typing.Optional[str] = None
    default_callback_auth: typing.Optional[CallbackAuth] = None
    public_inference: typing.Optional[bool] = None
    task_expires_seconds: typing.Optional[int] = None
    chat_template_override: typing.Optional[str] = None
    enable_startup_metrics: typing.Optional[bool] = None
    queue_message_timeout_seconds: typing.Optional[int] = None
    name: str
    model_name: str
    metadata: typing.Dict[str, typing.Any]
    min_workers: int
    max_workers: int
    per_worker: int
    labels: typing.Dict[str, str]
    source: typing.Optional[LlmSource] = None
    inference_framework_image_tag: typing.Optional[str] = None
    num_shards: typing.Optional[int] = None
    endpoint_type: typing.Optional[ModelEndpointType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateLlmModelEndpointV1Request_Lightllm(UniversalBaseModel):
    inference_framework: typing.Literal["lightllm"] = "lightllm"
    quantize: typing.Optional[Quantization] = None
    checkpoint_path: typing.Optional[str] = None
    post_inference_hooks: typing.Optional[typing.List[str]] = None
    cpus: typing.Optional[CreateLightLlmModelEndpointRequestCpus] = None
    gpus: typing.Optional[int] = None
    memory: typing.Optional[CreateLightLlmModelEndpointRequestMemory] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[CreateLightLlmModelEndpointRequestStorage] = None
    nodes_per_worker: typing.Optional[int] = None
    optimize_costs: typing.Optional[bool] = None
    prewarm: typing.Optional[bool] = None
    high_priority: typing.Optional[bool] = None
    billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = None
    default_callback_url: typing.Optional[str] = None
    default_callback_auth: typing.Optional[CallbackAuth] = None
    public_inference: typing.Optional[bool] = None
    task_expires_seconds: typing.Optional[int] = None
    chat_template_override: typing.Optional[str] = None
    enable_startup_metrics: typing.Optional[bool] = None
    queue_message_timeout_seconds: typing.Optional[int] = None
    name: str
    model_name: str
    metadata: typing.Dict[str, typing.Any]
    min_workers: int
    max_workers: int
    per_worker: int
    labels: typing.Dict[str, str]
    source: typing.Optional[LlmSource] = None
    inference_framework_image_tag: typing.Optional[str] = None
    num_shards: typing.Optional[int] = None
    endpoint_type: typing.Optional[ModelEndpointType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateLlmModelEndpointV1Request_TensorrtLlm(UniversalBaseModel):
    inference_framework: typing.Literal["tensorrt_llm"] = "tensorrt_llm"
    quantize: typing.Optional[Quantization] = None
    checkpoint_path: typing.Optional[str] = None
    post_inference_hooks: typing.Optional[typing.List[str]] = None
    cpus: typing.Optional[CreateTensorRtllmModelEndpointRequestCpus] = None
    gpus: typing.Optional[int] = None
    memory: typing.Optional[CreateTensorRtllmModelEndpointRequestMemory] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[CreateTensorRtllmModelEndpointRequestStorage] = None
    nodes_per_worker: typing.Optional[int] = None
    optimize_costs: typing.Optional[bool] = None
    prewarm: typing.Optional[bool] = None
    high_priority: typing.Optional[bool] = None
    billing_tags: typing.Optional[typing.Dict[str, typing.Any]] = None
    default_callback_url: typing.Optional[str] = None
    default_callback_auth: typing.Optional[CallbackAuth] = None
    public_inference: typing.Optional[bool] = None
    task_expires_seconds: typing.Optional[int] = None
    chat_template_override: typing.Optional[str] = None
    enable_startup_metrics: typing.Optional[bool] = None
    queue_message_timeout_seconds: typing.Optional[int] = None
    name: str
    model_name: str
    metadata: typing.Dict[str, typing.Any]
    min_workers: int
    max_workers: int
    per_worker: int
    labels: typing.Dict[str, str]
    source: typing.Optional[LlmSource] = None
    inference_framework_image_tag: typing.Optional[str] = None
    num_shards: typing.Optional[int] = None
    endpoint_type: typing.Optional[ModelEndpointType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


CreateLlmModelEndpointV1Request = typing_extensions.Annotated[
    typing.Union[
        CreateLlmModelEndpointV1Request_Vllm,
        CreateLlmModelEndpointV1Request_Sglang,
        CreateLlmModelEndpointV1Request_Deepspeed,
        CreateLlmModelEndpointV1Request_TextGenerationInference,
        CreateLlmModelEndpointV1Request_Lightllm,
        CreateLlmModelEndpointV1Request_TensorrtLlm,
    ],
    pydantic.Field(discriminator="inference_framework"),
]
