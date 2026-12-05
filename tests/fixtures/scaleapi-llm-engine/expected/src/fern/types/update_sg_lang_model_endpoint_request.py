

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .callback_auth import CallbackAuth
from .gpu_type import GpuType
from .llm_source import LlmSource
from .quantization import Quantization
from .update_sg_lang_model_endpoint_request_cpus import UpdateSgLangModelEndpointRequestCpus
from .update_sg_lang_model_endpoint_request_memory import UpdateSgLangModelEndpointRequestMemory
from .update_sg_lang_model_endpoint_request_storage import UpdateSgLangModelEndpointRequestStorage


class UpdateSgLangModelEndpointRequest(UniversalBaseModel):
    quantize: typing.Optional[Quantization] = None
    checkpoint_path: typing.Optional[str] = None
    post_inference_hooks: typing.Optional[typing.List[str]] = None
    cpus: typing.Optional[UpdateSgLangModelEndpointRequestCpus] = None
    gpus: typing.Optional[int] = None
    memory: typing.Optional[UpdateSgLangModelEndpointRequestMemory] = None
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[UpdateSgLangModelEndpointRequestStorage] = None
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
    trust_remote_code: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to trust remote code from Hugging face hub. This is only applicable to models whose code is not supported natively by the transformers library (e.g. deepseek). Default to False.
    """

    tp_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The tensor parallel size.
    """

    skip_tokenizer_init: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If set, skip init tokenizer and pass input_ids in generate request
    """

    load_format: typing.Optional[str] = pydantic.Field(default=None)
    """
    The format of the model weights to load.
    """

    dtype: typing.Optional[str] = pydantic.Field(default=None)
    """
    Data type for model weights and activations.
    """

    kv_cache_dtype: typing.Optional[str] = pydantic.Field(default=None)
    """
    Data type for kv cache storage. "auto" will use model data type.
    """

    quantization_param_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    Path to the JSON file containing the KV cache scaling factors.
    """

    quantization: typing.Optional[str] = pydantic.Field(default=None)
    """
    The quantization method.
    """

    context_length: typing.Optional[int] = pydantic.Field(default=None)
    """
    The model's maximum context length.
    """

    device: typing.Optional[str] = pydantic.Field(default=None)
    """
    The device type.
    """

    served_model_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Override the model name returned by the v1/models endpoint in OpenAI API server.
    """

    chat_template: typing.Optional[str] = pydantic.Field(default=None)
    """
    The builtin chat template name or path of the chat template file.
    """

    is_embedding: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to use a CausalLM as an embedding model.
    """

    revision: typing.Optional[str] = pydantic.Field(default=None)
    """
    The specific model version to use.
    """

    mem_fraction_static: typing.Optional[float] = pydantic.Field(default=None)
    """
    The fraction of the memory used for static allocation.
    """

    max_running_requests: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of running requests.
    """

    max_total_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of tokens in the memory pool.
    """

    chunked_prefill_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of tokens in a chunk for the chunked prefill.
    """

    max_prefill_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of tokens in a prefill batch.
    """

    schedule_policy: typing.Optional[str] = pydantic.Field(default=None)
    """
    The scheduling policy of the requests.
    """

    schedule_conservativeness: typing.Optional[float] = pydantic.Field(default=None)
    """
    How conservative the schedule policy is.
    """

    cpu_offload_gb: typing.Optional[int] = pydantic.Field(default=None)
    """
    How many GBs of RAM to reserve for CPU offloading
    """

    prefill_only_one_req: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, we only prefill one request at one prefill batch
    """

    stream_interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    The interval for streaming in terms of the token length.
    """

    random_seed: typing.Optional[int] = pydantic.Field(default=None)
    """
    The random seed.
    """

    constrained_json_whitespace_pattern: typing.Optional[str] = pydantic.Field(default=None)
    """
    Regex pattern for syntactic whitespaces allowed in JSON constrained output.
    """

    watchdog_timeout: typing.Optional[float] = pydantic.Field(default=None)
    """
    Set watchdog timeout in seconds.
    """

    download_dir: typing.Optional[str] = pydantic.Field(default=None)
    """
    Model download directory.
    """

    base_gpu_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The base GPU ID to start allocating GPUs from.
    """

    log_level: typing.Optional[str] = pydantic.Field(default=None)
    """
    The logging level of all loggers.
    """

    log_level_http: typing.Optional[str] = pydantic.Field(default=None)
    """
    The logging level of HTTP server.
    """

    log_requests: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Log the inputs and outputs of all requests.
    """

    show_time_cost: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Show time cost of custom marks.
    """

    enable_metrics: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable log prometheus metrics.
    """

    decode_log_interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    The log interval of decode batch.
    """

    api_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Set API key of the server.
    """

    file_storage_pth: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path of the file storage in backend.
    """

    enable_cache_report: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Return number of cached tokens in usage.prompt_tokens_details.
    """

    data_parallel_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The data parallelism size.
    """

    load_balance_method: typing.Optional[str] = pydantic.Field(default=None)
    """
    The load balancing strategy for data parallelism.
    """

    expert_parallel_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The expert parallelism size.
    """

    dist_init_addr: typing.Optional[str] = pydantic.Field(default=None)
    """
    The host address for initializing distributed backend.
    """

    nnodes: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of nodes.
    """

    node_rank: typing.Optional[int] = pydantic.Field(default=None)
    """
    The node rank.
    """

    json_model_override_args: typing.Optional[str] = pydantic.Field(default=None)
    """
    A dictionary in JSON string format used to override default model configurations.
    """

    lora_paths: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of LoRA adapters.
    """

    max_loras_per_batch: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of adapters for a running batch.
    """

    attention_backend: typing.Optional[str] = pydantic.Field(default=None)
    """
    Choose the kernels for attention layers.
    """

    sampling_backend: typing.Optional[str] = pydantic.Field(default=None)
    """
    Choose the kernels for sampling layers.
    """

    grammar_backend: typing.Optional[str] = pydantic.Field(default=None)
    """
    Choose the backend for grammar-guided decoding.
    """

    speculative_algorithm: typing.Optional[str] = pydantic.Field(default=None)
    """
    Speculative algorithm.
    """

    speculative_draft_model_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path of the draft model weights.
    """

    speculative_num_steps: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of steps sampled from draft model in Speculative Decoding.
    """

    speculative_num_draft_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of token sampled from draft model in Speculative Decoding.
    """

    speculative_eagle_topk: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of token sampled from draft model in eagle2 each step.
    """

    enable_double_sparsity: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable double sparsity attention
    """

    ds_channel_config_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path of the double sparsity channel config
    """

    ds_heavy_channel_num: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of heavy channels in double sparsity attention
    """

    ds_heavy_token_num: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of heavy tokens in double sparsity attention
    """

    ds_heavy_channel_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of heavy channels in double sparsity attention
    """

    ds_sparse_decode_threshold: typing.Optional[int] = pydantic.Field(default=None)
    """
    The threshold for sparse decoding in double sparsity attention
    """

    disable_radix_cache: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Disable RadixAttention for prefix caching.
    """

    disable_jump_forward: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Disable jump-forward for grammar-guided decoding.
    """

    disable_cuda_graph: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Disable cuda graph.
    """

    disable_cuda_graph_padding: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Disable cuda graph when padding is needed.
    """

    disable_outlines_disk_cache: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Disable disk cache of outlines.
    """

    disable_custom_all_reduce: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Disable the custom all-reduce kernel.
    """

    disable_mla: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Disable Multi-head Latent Attention (MLA) for DeepSeek-V2.
    """

    disable_overlap_schedule: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Disable the overlap scheduler.
    """

    enable_mixed_chunk: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable mixing prefill and decode in a batch when using chunked prefill.
    """

    enable_dp_attention: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable data parallelism for attention and tensor parallelism for FFN.
    """

    enable_ep_moe: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable expert parallelism for moe.
    """

    enable_torch_compile: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Optimize the model with torch.compile.
    """

    torch_compile_max_bs: typing.Optional[int] = pydantic.Field(default=None)
    """
    Set the maximum batch size when using torch compile.
    """

    cuda_graph_max_bs: typing.Optional[int] = pydantic.Field(default=None)
    """
    Set the maximum batch size for cuda graph.
    """

    cuda_graph_bs: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Set the list of batch sizes for cuda graph.
    """

    torchao_config: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optimize the model with torchao.
    """

    enable_nan_detection: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable the NaN detection for debugging purposes.
    """

    enable_p2p_check: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable P2P check for GPU access.
    """

    triton_attention_reduce_in_fp32: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Cast the intermediate attention results to fp32.
    """

    triton_attention_num_kv_splits: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of KV splits in flash decoding Triton kernel.
    """

    num_continuous_decode_steps: typing.Optional[int] = pydantic.Field(default=None)
    """
    Run multiple continuous decoding steps to reduce scheduling overhead.
    """

    delete_ckpt_after_loading: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Delete the model checkpoint after loading the model.
    """

    enable_memory_saver: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allow saving memory using release_memory_occupation and resume_memory_occupation
    """

    allow_auto_truncate: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allow automatically truncating requests that exceed the maximum input length.
    """

    enable_custom_logit_processor: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable users to pass custom logit processors to the server.
    """

    tool_call_parser: typing.Optional[str] = pydantic.Field(default=None)
    """
    Specify the parser for handling tool-call interactions.
    """

    huggingface_repo: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Hugging Face repository ID.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
