



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .annotation import Annotation
    from .annotation_type import AnnotationType
    from .audio import Audio
    from .audio1 import Audio1
    from .audio2 import Audio2
    from .audio2format import Audio2Format
    from .batch_completions_job import BatchCompletionsJob
    from .batch_completions_job_status import BatchCompletionsJobStatus
    from .batch_completions_model_config import BatchCompletionsModelConfig
    from .batch_job_serialization_format import BatchJobSerializationFormat
    from .batch_job_status import BatchJobStatus
    from .callback_auth import CallbackAuth, CallbackAuth_Basic, CallbackAuth_Mtls
    from .callback_basic_auth import CallbackBasicAuth
    from .callbackm_tls_auth import CallbackmTlsAuth
    from .cancel_batch_completions_v2response import CancelBatchCompletionsV2Response
    from .cancel_fine_tune_response import CancelFineTuneResponse
    from .chat_completion_function_call_option import ChatCompletionFunctionCallOption
    from .chat_completion_functions import ChatCompletionFunctions
    from .chat_completion_message_tool_call import ChatCompletionMessageToolCall
    from .chat_completion_message_tool_call_chunk import ChatCompletionMessageToolCallChunk
    from .chat_completion_message_tool_call_chunk_type import ChatCompletionMessageToolCallChunkType
    from .chat_completion_message_tool_call_type import ChatCompletionMessageToolCallType
    from .chat_completion_message_tool_calls_input import ChatCompletionMessageToolCallsInput
    from .chat_completion_message_tool_calls_output import ChatCompletionMessageToolCallsOutput
    from .chat_completion_named_tool_choice import ChatCompletionNamedToolChoice
    from .chat_completion_named_tool_choice_type import ChatCompletionNamedToolChoiceType
    from .chat_completion_request_assistant_message import ChatCompletionRequestAssistantMessage
    from .chat_completion_request_assistant_message_content import ChatCompletionRequestAssistantMessageContent
    from .chat_completion_request_assistant_message_content_part import (
        ChatCompletionRequestAssistantMessageContentPart,
        ChatCompletionRequestAssistantMessageContentPart_Refusal,
        ChatCompletionRequestAssistantMessageContentPart_Text,
    )
    from .chat_completion_request_developer_message import ChatCompletionRequestDeveloperMessage
    from .chat_completion_request_developer_message_content import ChatCompletionRequestDeveloperMessageContent
    from .chat_completion_request_function_message import ChatCompletionRequestFunctionMessage
    from .chat_completion_request_message import (
        ChatCompletionRequestMessage,
        ChatCompletionRequestMessage_Assistant,
        ChatCompletionRequestMessage_Developer,
        ChatCompletionRequestMessage_Function,
        ChatCompletionRequestMessage_System,
        ChatCompletionRequestMessage_Tool,
        ChatCompletionRequestMessage_User,
    )
    from .chat_completion_request_message_content_part_audio import ChatCompletionRequestMessageContentPartAudio
    from .chat_completion_request_message_content_part_file import ChatCompletionRequestMessageContentPartFile
    from .chat_completion_request_message_content_part_image import ChatCompletionRequestMessageContentPartImage
    from .chat_completion_request_message_content_part_refusal import ChatCompletionRequestMessageContentPartRefusal
    from .chat_completion_request_message_content_part_text import ChatCompletionRequestMessageContentPartText
    from .chat_completion_request_message_content_part_text_type import ChatCompletionRequestMessageContentPartTextType
    from .chat_completion_request_system_message import ChatCompletionRequestSystemMessage
    from .chat_completion_request_system_message_content import ChatCompletionRequestSystemMessageContent
    from .chat_completion_request_system_message_content_part import ChatCompletionRequestSystemMessageContentPart
    from .chat_completion_request_tool_message import ChatCompletionRequestToolMessage
    from .chat_completion_request_tool_message_content import ChatCompletionRequestToolMessageContent
    from .chat_completion_request_tool_message_content_part import ChatCompletionRequestToolMessageContentPart
    from .chat_completion_request_user_message import ChatCompletionRequestUserMessage
    from .chat_completion_request_user_message_content import ChatCompletionRequestUserMessageContent
    from .chat_completion_request_user_message_content_part import (
        ChatCompletionRequestUserMessageContentPart,
        ChatCompletionRequestUserMessageContentPart_File,
        ChatCompletionRequestUserMessageContentPart_ImageUrl,
        ChatCompletionRequestUserMessageContentPart_InputAudio,
        ChatCompletionRequestUserMessageContentPart_Text,
    )
    from .chat_completion_response_message import ChatCompletionResponseMessage
    from .chat_completion_response_message_role import ChatCompletionResponseMessageRole
    from .chat_completion_stream_options import ChatCompletionStreamOptions
    from .chat_completion_stream_response_delta import ChatCompletionStreamResponseDelta
    from .chat_completion_stream_response_delta_role import ChatCompletionStreamResponseDeltaRole
    from .chat_completion_token_logprob import ChatCompletionTokenLogprob
    from .chat_completion_tool import ChatCompletionTool
    from .chat_completion_tool_choice_option import ChatCompletionToolChoiceOption
    from .chat_completion_tool_choice_option_zero import ChatCompletionToolChoiceOptionZero
    from .chat_completion_tool_type import ChatCompletionToolType
    from .chat_completion_v2chat_completions_post_response import ChatCompletionV2ChatCompletionsPostResponse
    from .chat_completion_v2request_function_call import ChatCompletionV2RequestFunctionCall
    from .chat_completion_v2request_function_call_zero import ChatCompletionV2RequestFunctionCallZero
    from .chat_completion_v2request_response_format import (
        ChatCompletionV2RequestResponseFormat,
        ChatCompletionV2RequestResponseFormat_JsonObject,
        ChatCompletionV2RequestResponseFormat_JsonSchema,
        ChatCompletionV2RequestResponseFormat_Text,
    )
    from .chat_completion_v2stream_error_chunk import ChatCompletionV2StreamErrorChunk
    from .choice import Choice
    from .choice1 import Choice1
    from .choice1finish_reason import Choice1FinishReason
    from .choice2 import Choice2
    from .choice2finish_reason import Choice2FinishReason
    from .choice_finish_reason import ChoiceFinishReason
    from .cloudpickle_artifact_flavor import CloudpickleArtifactFlavor
    from .cloudpickle_artifact_flavor_framework import (
        CloudpickleArtifactFlavorFramework,
        CloudpickleArtifactFlavorFramework_CustomBaseImage,
        CloudpickleArtifactFlavorFramework_Pytorch,
        CloudpickleArtifactFlavorFramework_Tensorflow,
    )
    from .completion_output import CompletionOutput
    from .completion_stream_output import CompletionStreamOutput
    from .completion_stream_v1response import CompletionStreamV1Response
    from .completion_sync_v1response import CompletionSyncV1Response
    from .completion_tokens_details import CompletionTokensDetails
    from .completion_usage import CompletionUsage
    from .completion_v2completions_post_response import CompletionV2CompletionsPostResponse
    from .completion_v2request_prompt import CompletionV2RequestPrompt
    from .completion_v2request_response_format import (
        CompletionV2RequestResponseFormat,
        CompletionV2RequestResponseFormat_JsonObject,
        CompletionV2RequestResponseFormat_JsonSchema,
        CompletionV2RequestResponseFormat_Text,
    )
    from .completion_v2stream_error_chunk import CompletionV2StreamErrorChunk
    from .content import Content
    from .content1 import Content1
    from .content2 import Content2
    from .content3 import Content3
    from .content4 import Content4
    from .content8 import Content8
    from .create_async_task_v1response import CreateAsyncTaskV1Response
    from .create_batch_completions_v1model_config import CreateBatchCompletionsV1ModelConfig
    from .create_batch_completions_v1request_content import CreateBatchCompletionsV1RequestContent
    from .create_batch_completions_v1request_cpus import CreateBatchCompletionsV1RequestCpus
    from .create_batch_completions_v1request_memory import CreateBatchCompletionsV1RequestMemory
    from .create_batch_completions_v1request_storage import CreateBatchCompletionsV1RequestStorage
    from .create_batch_completions_v1response import CreateBatchCompletionsV1Response
    from .create_batch_completions_v2request_content import CreateBatchCompletionsV2RequestContent
    from .create_batch_completions_v2request_cpus import CreateBatchCompletionsV2RequestCpus
    from .create_batch_completions_v2request_memory import CreateBatchCompletionsV2RequestMemory
    from .create_batch_completions_v2request_storage import CreateBatchCompletionsV2RequestStorage
    from .create_batch_job_resource_requests import CreateBatchJobResourceRequests
    from .create_batch_job_resource_requests_cpus import CreateBatchJobResourceRequestsCpus
    from .create_batch_job_resource_requests_memory import CreateBatchJobResourceRequestsMemory
    from .create_batch_job_resource_requests_storage import CreateBatchJobResourceRequestsStorage
    from .create_batch_job_v1response import CreateBatchJobV1Response
    from .create_chat_completion_response import CreateChatCompletionResponse
    from .create_chat_completion_response_object import CreateChatCompletionResponseObject
    from .create_chat_completion_stream_response import CreateChatCompletionStreamResponse
    from .create_chat_completion_stream_response_object import CreateChatCompletionStreamResponseObject
    from .create_completion_response import CreateCompletionResponse
    from .create_completion_response_object import CreateCompletionResponseObject
    from .create_deep_speed_model_endpoint_request import CreateDeepSpeedModelEndpointRequest
    from .create_deep_speed_model_endpoint_request_cpus import CreateDeepSpeedModelEndpointRequestCpus
    from .create_deep_speed_model_endpoint_request_memory import CreateDeepSpeedModelEndpointRequestMemory
    from .create_deep_speed_model_endpoint_request_storage import CreateDeepSpeedModelEndpointRequestStorage
    from .create_docker_image_batch_job_bundle_v1response import CreateDockerImageBatchJobBundleV1Response
    from .create_docker_image_batch_job_resource_requests import CreateDockerImageBatchJobResourceRequests
    from .create_docker_image_batch_job_resource_requests_cpus import CreateDockerImageBatchJobResourceRequestsCpus
    from .create_docker_image_batch_job_resource_requests_memory import CreateDockerImageBatchJobResourceRequestsMemory
    from .create_docker_image_batch_job_resource_requests_storage import (
        CreateDockerImageBatchJobResourceRequestsStorage,
    )
    from .create_docker_image_batch_job_v1response import CreateDockerImageBatchJobV1Response
    from .create_fine_tune_request_hyperparameters_value import CreateFineTuneRequestHyperparametersValue
    from .create_fine_tune_response import CreateFineTuneResponse
    from .create_light_llm_model_endpoint_request import CreateLightLlmModelEndpointRequest
    from .create_light_llm_model_endpoint_request_cpus import CreateLightLlmModelEndpointRequestCpus
    from .create_light_llm_model_endpoint_request_memory import CreateLightLlmModelEndpointRequestMemory
    from .create_light_llm_model_endpoint_request_storage import CreateLightLlmModelEndpointRequestStorage
    from .create_llm_model_endpoint_v1request import (
        CreateLlmModelEndpointV1Request,
        CreateLlmModelEndpointV1Request_Deepspeed,
        CreateLlmModelEndpointV1Request_Lightllm,
        CreateLlmModelEndpointV1Request_Sglang,
        CreateLlmModelEndpointV1Request_TensorrtLlm,
        CreateLlmModelEndpointV1Request_TextGenerationInference,
        CreateLlmModelEndpointV1Request_Vllm,
    )
    from .create_llm_model_endpoint_v1response import CreateLlmModelEndpointV1Response
    from .create_model_bundle_v1response import CreateModelBundleV1Response
    from .create_model_bundle_v2request_flavor import (
        CreateModelBundleV2RequestFlavor,
        CreateModelBundleV2RequestFlavor_CloudpickleArtifact,
        CreateModelBundleV2RequestFlavor_RunnableImage,
        CreateModelBundleV2RequestFlavor_StreamingEnhancedRunnableImage,
        CreateModelBundleV2RequestFlavor_TritonEnhancedRunnableImage,
        CreateModelBundleV2RequestFlavor_ZipArtifact,
    )
    from .create_model_bundle_v2response import CreateModelBundleV2Response
    from .create_model_endpoint_v1request_cpus import CreateModelEndpointV1RequestCpus
    from .create_model_endpoint_v1request_memory import CreateModelEndpointV1RequestMemory
    from .create_model_endpoint_v1request_storage import CreateModelEndpointV1RequestStorage
    from .create_model_endpoint_v1response import CreateModelEndpointV1Response
    from .create_sg_lang_model_endpoint_request import CreateSgLangModelEndpointRequest
    from .create_sg_lang_model_endpoint_request_cpus import CreateSgLangModelEndpointRequestCpus
    from .create_sg_lang_model_endpoint_request_memory import CreateSgLangModelEndpointRequestMemory
    from .create_sg_lang_model_endpoint_request_storage import CreateSgLangModelEndpointRequestStorage
    from .create_tensor_rtllm_model_endpoint_request import CreateTensorRtllmModelEndpointRequest
    from .create_tensor_rtllm_model_endpoint_request_cpus import CreateTensorRtllmModelEndpointRequestCpus
    from .create_tensor_rtllm_model_endpoint_request_memory import CreateTensorRtllmModelEndpointRequestMemory
    from .create_tensor_rtllm_model_endpoint_request_storage import CreateTensorRtllmModelEndpointRequestStorage
    from .create_text_generation_inference_model_endpoint_request import (
        CreateTextGenerationInferenceModelEndpointRequest,
    )
    from .create_text_generation_inference_model_endpoint_request_cpus import (
        CreateTextGenerationInferenceModelEndpointRequestCpus,
    )
    from .create_text_generation_inference_model_endpoint_request_memory import (
        CreateTextGenerationInferenceModelEndpointRequestMemory,
    )
    from .create_text_generation_inference_model_endpoint_request_storage import (
        CreateTextGenerationInferenceModelEndpointRequestStorage,
    )
    from .create_trigger_v1response import CreateTriggerV1Response
    from .create_vllm_model_endpoint_request import CreateVllmModelEndpointRequest
    from .create_vllm_model_endpoint_request_cpus import CreateVllmModelEndpointRequestCpus
    from .create_vllm_model_endpoint_request_memory import CreateVllmModelEndpointRequestMemory
    from .create_vllm_model_endpoint_request_storage import CreateVllmModelEndpointRequestStorage
    from .custom_framework import CustomFramework
    from .delete_file_response import DeleteFileResponse
    from .delete_llm_endpoint_response import DeleteLlmEndpointResponse
    from .delete_model_endpoint_v1response import DeleteModelEndpointV1Response
    from .delete_trigger_v1response import DeleteTriggerV1Response
    from .docker_image_batch_job import DockerImageBatchJob
    from .docker_image_batch_job_bundle_v1response import DockerImageBatchJobBundleV1Response
    from .file import File
    from .filtered_chat_completion_v2request import FilteredChatCompletionV2Request
    from .filtered_chat_completion_v2request_function_call import FilteredChatCompletionV2RequestFunctionCall
    from .filtered_chat_completion_v2request_function_call_zero import FilteredChatCompletionV2RequestFunctionCallZero
    from .filtered_chat_completion_v2request_response_format import (
        FilteredChatCompletionV2RequestResponseFormat,
        FilteredChatCompletionV2RequestResponseFormat_JsonObject,
        FilteredChatCompletionV2RequestResponseFormat_JsonSchema,
        FilteredChatCompletionV2RequestResponseFormat_Text,
    )
    from .filtered_completion_v2request import FilteredCompletionV2Request
    from .filtered_completion_v2request_prompt import FilteredCompletionV2RequestPrompt
    from .filtered_completion_v2request_response_format import (
        FilteredCompletionV2RequestResponseFormat,
        FilteredCompletionV2RequestResponseFormat_JsonObject,
        FilteredCompletionV2RequestResponseFormat_JsonSchema,
        FilteredCompletionV2RequestResponseFormat_Text,
    )
    from .function1 import Function1
    from .function2 import Function2
    from .function3 import Function3
    from .function_call import FunctionCall
    from .function_call2 import FunctionCall2
    from .function_object import FunctionObject
    from .function_parameters import FunctionParameters
    from .get_async_task_v1response import GetAsyncTaskV1Response
    from .get_batch_completion_v2response import GetBatchCompletionV2Response
    from .get_batch_job_v1response import GetBatchJobV1Response
    from .get_docker_image_batch_job_v1response import GetDockerImageBatchJobV1Response
    from .get_file_content_response import GetFileContentResponse
    from .get_file_response import GetFileResponse
    from .get_fine_tune_events_response import GetFineTuneEventsResponse
    from .get_fine_tune_response import GetFineTuneResponse
    from .get_llm_model_endpoint_v1response import GetLlmModelEndpointV1Response
    from .get_model_endpoint_v1response import GetModelEndpointV1Response
    from .get_trigger_v1response import GetTriggerV1Response
    from .gpu_type import GpuType
    from .http_validation_error import HttpValidationError
    from .image_url import ImageUrl
    from .image_url_detail import ImageUrlDetail
    from .input_audio import InputAudio
    from .input_audio_format import InputAudioFormat
    from .json_schema import JsonSchema
    from .list_docker_image_batch_job_bundle_v1response import ListDockerImageBatchJobBundleV1Response
    from .list_docker_image_batch_jobs_v1response import ListDockerImageBatchJobsV1Response
    from .list_files_response import ListFilesResponse
    from .list_fine_tunes_response import ListFineTunesResponse
    from .list_llm_model_endpoints_v1response import ListLlmModelEndpointsV1Response
    from .list_model_bundles_v1response import ListModelBundlesV1Response
    from .list_model_bundles_v2response import ListModelBundlesV2Response
    from .list_model_endpoints_v1response import ListModelEndpointsV1Response
    from .list_triggers_v1response import ListTriggersV1Response
    from .llm_fine_tune_event import LlmFineTuneEvent
    from .llm_inference_framework import LlmInferenceFramework
    from .llm_source import LlmSource
    from .logprobs import Logprobs
    from .logprobs2 import Logprobs2
    from .metadata import Metadata
    from .model_bundle_environment_params import ModelBundleEnvironmentParams
    from .model_bundle_framework_type import ModelBundleFrameworkType
    from .model_bundle_order_by import ModelBundleOrderBy
    from .model_bundle_packaging_type import ModelBundlePackagingType
    from .model_bundle_v1response import ModelBundleV1Response
    from .model_bundle_v2response import ModelBundleV2Response
    from .model_bundle_v2response_flavor import (
        ModelBundleV2ResponseFlavor,
        ModelBundleV2ResponseFlavor_CloudpickleArtifact,
        ModelBundleV2ResponseFlavor_RunnableImage,
        ModelBundleV2ResponseFlavor_StreamingEnhancedRunnableImage,
        ModelBundleV2ResponseFlavor_TritonEnhancedRunnableImage,
        ModelBundleV2ResponseFlavor_ZipArtifact,
    )
    from .model_download_response import ModelDownloadResponse
    from .model_endpoint_deployment_state import ModelEndpointDeploymentState
    from .model_endpoint_order_by import ModelEndpointOrderBy
    from .model_endpoint_resource_state import ModelEndpointResourceState
    from .model_endpoint_resource_state_cpus import ModelEndpointResourceStateCpus
    from .model_endpoint_resource_state_memory import ModelEndpointResourceStateMemory
    from .model_endpoint_resource_state_storage import ModelEndpointResourceStateStorage
    from .model_endpoint_status import ModelEndpointStatus
    from .model_endpoint_type import ModelEndpointType
    from .parallel_tool_calls import ParallelToolCalls
    from .prediction_content import PredictionContent
    from .prediction_content_content import PredictionContentContent
    from .prediction_content_type import PredictionContentType
    from .prompt import Prompt
    from .prompt1 import Prompt1
    from .prompt1item import Prompt1Item
    from .prompt_tokens_details import PromptTokensDetails
    from .pytorch_framework import PytorchFramework
    from .quantization import Quantization
    from .reasoning_effort import ReasoningEffort
    from .request_schema import RequestSchema
    from .response_format_json_object import ResponseFormatJsonObject
    from .response_format_json_schema import ResponseFormatJsonSchema
    from .response_format_json_schema_schema import ResponseFormatJsonSchemaSchema
    from .response_format_text import ResponseFormatText
    from .response_modalities import ResponseModalities
    from .response_modalities_item import ResponseModalitiesItem
    from .response_schema import ResponseSchema
    from .restart_model_endpoint_v1response import RestartModelEndpointV1Response
    from .runnable_image_flavor import RunnableImageFlavor
    from .runnable_image_flavor_protocol import RunnableImageFlavorProtocol
    from .service_tier import ServiceTier
    from .stop_configuration import StopConfiguration
    from .stop_configuration1 import StopConfiguration1
    from .stream_error import StreamError
    from .stream_error_content import StreamErrorContent
    from .streaming_enhanced_runnable_image_flavor import StreamingEnhancedRunnableImageFlavor
    from .streaming_enhanced_runnable_image_flavor_protocol import StreamingEnhancedRunnableImageFlavorProtocol
    from .sync_endpoint_predict_v1request import SyncEndpointPredictV1Request
    from .sync_endpoint_predict_v1response import SyncEndpointPredictV1Response
    from .task_status import TaskStatus
    from .tensorflow_framework import TensorflowFramework
    from .token_output import TokenOutput
    from .tool_config import ToolConfig
    from .top_logprob import TopLogprob
    from .triton_enhanced_runnable_image_flavor import TritonEnhancedRunnableImageFlavor
    from .triton_enhanced_runnable_image_flavor_protocol import TritonEnhancedRunnableImageFlavorProtocol
    from .update_batch_completions_v2response import UpdateBatchCompletionsV2Response
    from .update_batch_job_v1response import UpdateBatchJobV1Response
    from .update_deep_speed_model_endpoint_request import UpdateDeepSpeedModelEndpointRequest
    from .update_deep_speed_model_endpoint_request_cpus import UpdateDeepSpeedModelEndpointRequestCpus
    from .update_deep_speed_model_endpoint_request_memory import UpdateDeepSpeedModelEndpointRequestMemory
    from .update_deep_speed_model_endpoint_request_storage import UpdateDeepSpeedModelEndpointRequestStorage
    from .update_docker_image_batch_job_v1response import UpdateDockerImageBatchJobV1Response
    from .update_llm_model_endpoint_v1request import (
        UpdateLlmModelEndpointV1Request,
        UpdateLlmModelEndpointV1Request_Deepspeed,
        UpdateLlmModelEndpointV1Request_Sglang,
        UpdateLlmModelEndpointV1Request_TextGenerationInference,
        UpdateLlmModelEndpointV1Request_Vllm,
    )
    from .update_llm_model_endpoint_v1response import UpdateLlmModelEndpointV1Response
    from .update_model_endpoint_v1request_cpus import UpdateModelEndpointV1RequestCpus
    from .update_model_endpoint_v1request_memory import UpdateModelEndpointV1RequestMemory
    from .update_model_endpoint_v1request_storage import UpdateModelEndpointV1RequestStorage
    from .update_model_endpoint_v1response import UpdateModelEndpointV1Response
    from .update_sg_lang_model_endpoint_request import UpdateSgLangModelEndpointRequest
    from .update_sg_lang_model_endpoint_request_cpus import UpdateSgLangModelEndpointRequestCpus
    from .update_sg_lang_model_endpoint_request_memory import UpdateSgLangModelEndpointRequestMemory
    from .update_sg_lang_model_endpoint_request_storage import UpdateSgLangModelEndpointRequestStorage
    from .update_text_generation_inference_model_endpoint_request import (
        UpdateTextGenerationInferenceModelEndpointRequest,
    )
    from .update_text_generation_inference_model_endpoint_request_cpus import (
        UpdateTextGenerationInferenceModelEndpointRequestCpus,
    )
    from .update_text_generation_inference_model_endpoint_request_memory import (
        UpdateTextGenerationInferenceModelEndpointRequestMemory,
    )
    from .update_text_generation_inference_model_endpoint_request_storage import (
        UpdateTextGenerationInferenceModelEndpointRequestStorage,
    )
    from .update_trigger_v1response import UpdateTriggerV1Response
    from .update_vllm_model_endpoint_request import UpdateVllmModelEndpointRequest
    from .update_vllm_model_endpoint_request_cpus import UpdateVllmModelEndpointRequestCpus
    from .update_vllm_model_endpoint_request_memory import UpdateVllmModelEndpointRequestMemory
    from .update_vllm_model_endpoint_request_storage import UpdateVllmModelEndpointRequestStorage
    from .upload_file_response import UploadFileResponse
    from .url_citation import UrlCitation
    from .user_location import UserLocation
    from .user_location_type import UserLocationType
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .voice_ids_shared import VoiceIdsShared
    from .voice_ids_shared_one import VoiceIdsSharedOne
    from .web_search_context_size import WebSearchContextSize
    from .web_search_location import WebSearchLocation
    from .web_search_options import WebSearchOptions
    from .zip_artifact_flavor import ZipArtifactFlavor
    from .zip_artifact_flavor_framework import (
        ZipArtifactFlavorFramework,
        ZipArtifactFlavorFramework_CustomBaseImage,
        ZipArtifactFlavorFramework_Pytorch,
        ZipArtifactFlavorFramework_Tensorflow,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "Annotation": ".annotation",
    "AnnotationType": ".annotation_type",
    "Audio": ".audio",
    "Audio1": ".audio1",
    "Audio2": ".audio2",
    "Audio2Format": ".audio2format",
    "BatchCompletionsJob": ".batch_completions_job",
    "BatchCompletionsJobStatus": ".batch_completions_job_status",
    "BatchCompletionsModelConfig": ".batch_completions_model_config",
    "BatchJobSerializationFormat": ".batch_job_serialization_format",
    "BatchJobStatus": ".batch_job_status",
    "CallbackAuth": ".callback_auth",
    "CallbackAuth_Basic": ".callback_auth",
    "CallbackAuth_Mtls": ".callback_auth",
    "CallbackBasicAuth": ".callback_basic_auth",
    "CallbackmTlsAuth": ".callbackm_tls_auth",
    "CancelBatchCompletionsV2Response": ".cancel_batch_completions_v2response",
    "CancelFineTuneResponse": ".cancel_fine_tune_response",
    "ChatCompletionFunctionCallOption": ".chat_completion_function_call_option",
    "ChatCompletionFunctions": ".chat_completion_functions",
    "ChatCompletionMessageToolCall": ".chat_completion_message_tool_call",
    "ChatCompletionMessageToolCallChunk": ".chat_completion_message_tool_call_chunk",
    "ChatCompletionMessageToolCallChunkType": ".chat_completion_message_tool_call_chunk_type",
    "ChatCompletionMessageToolCallType": ".chat_completion_message_tool_call_type",
    "ChatCompletionMessageToolCallsInput": ".chat_completion_message_tool_calls_input",
    "ChatCompletionMessageToolCallsOutput": ".chat_completion_message_tool_calls_output",
    "ChatCompletionNamedToolChoice": ".chat_completion_named_tool_choice",
    "ChatCompletionNamedToolChoiceType": ".chat_completion_named_tool_choice_type",
    "ChatCompletionRequestAssistantMessage": ".chat_completion_request_assistant_message",
    "ChatCompletionRequestAssistantMessageContent": ".chat_completion_request_assistant_message_content",
    "ChatCompletionRequestAssistantMessageContentPart": ".chat_completion_request_assistant_message_content_part",
    "ChatCompletionRequestAssistantMessageContentPart_Refusal": ".chat_completion_request_assistant_message_content_part",
    "ChatCompletionRequestAssistantMessageContentPart_Text": ".chat_completion_request_assistant_message_content_part",
    "ChatCompletionRequestDeveloperMessage": ".chat_completion_request_developer_message",
    "ChatCompletionRequestDeveloperMessageContent": ".chat_completion_request_developer_message_content",
    "ChatCompletionRequestFunctionMessage": ".chat_completion_request_function_message",
    "ChatCompletionRequestMessage": ".chat_completion_request_message",
    "ChatCompletionRequestMessageContentPartAudio": ".chat_completion_request_message_content_part_audio",
    "ChatCompletionRequestMessageContentPartFile": ".chat_completion_request_message_content_part_file",
    "ChatCompletionRequestMessageContentPartImage": ".chat_completion_request_message_content_part_image",
    "ChatCompletionRequestMessageContentPartRefusal": ".chat_completion_request_message_content_part_refusal",
    "ChatCompletionRequestMessageContentPartText": ".chat_completion_request_message_content_part_text",
    "ChatCompletionRequestMessageContentPartTextType": ".chat_completion_request_message_content_part_text_type",
    "ChatCompletionRequestMessage_Assistant": ".chat_completion_request_message",
    "ChatCompletionRequestMessage_Developer": ".chat_completion_request_message",
    "ChatCompletionRequestMessage_Function": ".chat_completion_request_message",
    "ChatCompletionRequestMessage_System": ".chat_completion_request_message",
    "ChatCompletionRequestMessage_Tool": ".chat_completion_request_message",
    "ChatCompletionRequestMessage_User": ".chat_completion_request_message",
    "ChatCompletionRequestSystemMessage": ".chat_completion_request_system_message",
    "ChatCompletionRequestSystemMessageContent": ".chat_completion_request_system_message_content",
    "ChatCompletionRequestSystemMessageContentPart": ".chat_completion_request_system_message_content_part",
    "ChatCompletionRequestToolMessage": ".chat_completion_request_tool_message",
    "ChatCompletionRequestToolMessageContent": ".chat_completion_request_tool_message_content",
    "ChatCompletionRequestToolMessageContentPart": ".chat_completion_request_tool_message_content_part",
    "ChatCompletionRequestUserMessage": ".chat_completion_request_user_message",
    "ChatCompletionRequestUserMessageContent": ".chat_completion_request_user_message_content",
    "ChatCompletionRequestUserMessageContentPart": ".chat_completion_request_user_message_content_part",
    "ChatCompletionRequestUserMessageContentPart_File": ".chat_completion_request_user_message_content_part",
    "ChatCompletionRequestUserMessageContentPart_ImageUrl": ".chat_completion_request_user_message_content_part",
    "ChatCompletionRequestUserMessageContentPart_InputAudio": ".chat_completion_request_user_message_content_part",
    "ChatCompletionRequestUserMessageContentPart_Text": ".chat_completion_request_user_message_content_part",
    "ChatCompletionResponseMessage": ".chat_completion_response_message",
    "ChatCompletionResponseMessageRole": ".chat_completion_response_message_role",
    "ChatCompletionStreamOptions": ".chat_completion_stream_options",
    "ChatCompletionStreamResponseDelta": ".chat_completion_stream_response_delta",
    "ChatCompletionStreamResponseDeltaRole": ".chat_completion_stream_response_delta_role",
    "ChatCompletionTokenLogprob": ".chat_completion_token_logprob",
    "ChatCompletionTool": ".chat_completion_tool",
    "ChatCompletionToolChoiceOption": ".chat_completion_tool_choice_option",
    "ChatCompletionToolChoiceOptionZero": ".chat_completion_tool_choice_option_zero",
    "ChatCompletionToolType": ".chat_completion_tool_type",
    "ChatCompletionV2ChatCompletionsPostResponse": ".chat_completion_v2chat_completions_post_response",
    "ChatCompletionV2RequestFunctionCall": ".chat_completion_v2request_function_call",
    "ChatCompletionV2RequestFunctionCallZero": ".chat_completion_v2request_function_call_zero",
    "ChatCompletionV2RequestResponseFormat": ".chat_completion_v2request_response_format",
    "ChatCompletionV2RequestResponseFormat_JsonObject": ".chat_completion_v2request_response_format",
    "ChatCompletionV2RequestResponseFormat_JsonSchema": ".chat_completion_v2request_response_format",
    "ChatCompletionV2RequestResponseFormat_Text": ".chat_completion_v2request_response_format",
    "ChatCompletionV2StreamErrorChunk": ".chat_completion_v2stream_error_chunk",
    "Choice": ".choice",
    "Choice1": ".choice1",
    "Choice1FinishReason": ".choice1finish_reason",
    "Choice2": ".choice2",
    "Choice2FinishReason": ".choice2finish_reason",
    "ChoiceFinishReason": ".choice_finish_reason",
    "CloudpickleArtifactFlavor": ".cloudpickle_artifact_flavor",
    "CloudpickleArtifactFlavorFramework": ".cloudpickle_artifact_flavor_framework",
    "CloudpickleArtifactFlavorFramework_CustomBaseImage": ".cloudpickle_artifact_flavor_framework",
    "CloudpickleArtifactFlavorFramework_Pytorch": ".cloudpickle_artifact_flavor_framework",
    "CloudpickleArtifactFlavorFramework_Tensorflow": ".cloudpickle_artifact_flavor_framework",
    "CompletionOutput": ".completion_output",
    "CompletionStreamOutput": ".completion_stream_output",
    "CompletionStreamV1Response": ".completion_stream_v1response",
    "CompletionSyncV1Response": ".completion_sync_v1response",
    "CompletionTokensDetails": ".completion_tokens_details",
    "CompletionUsage": ".completion_usage",
    "CompletionV2CompletionsPostResponse": ".completion_v2completions_post_response",
    "CompletionV2RequestPrompt": ".completion_v2request_prompt",
    "CompletionV2RequestResponseFormat": ".completion_v2request_response_format",
    "CompletionV2RequestResponseFormat_JsonObject": ".completion_v2request_response_format",
    "CompletionV2RequestResponseFormat_JsonSchema": ".completion_v2request_response_format",
    "CompletionV2RequestResponseFormat_Text": ".completion_v2request_response_format",
    "CompletionV2StreamErrorChunk": ".completion_v2stream_error_chunk",
    "Content": ".content",
    "Content1": ".content1",
    "Content2": ".content2",
    "Content3": ".content3",
    "Content4": ".content4",
    "Content8": ".content8",
    "CreateAsyncTaskV1Response": ".create_async_task_v1response",
    "CreateBatchCompletionsV1ModelConfig": ".create_batch_completions_v1model_config",
    "CreateBatchCompletionsV1RequestContent": ".create_batch_completions_v1request_content",
    "CreateBatchCompletionsV1RequestCpus": ".create_batch_completions_v1request_cpus",
    "CreateBatchCompletionsV1RequestMemory": ".create_batch_completions_v1request_memory",
    "CreateBatchCompletionsV1RequestStorage": ".create_batch_completions_v1request_storage",
    "CreateBatchCompletionsV1Response": ".create_batch_completions_v1response",
    "CreateBatchCompletionsV2RequestContent": ".create_batch_completions_v2request_content",
    "CreateBatchCompletionsV2RequestCpus": ".create_batch_completions_v2request_cpus",
    "CreateBatchCompletionsV2RequestMemory": ".create_batch_completions_v2request_memory",
    "CreateBatchCompletionsV2RequestStorage": ".create_batch_completions_v2request_storage",
    "CreateBatchJobResourceRequests": ".create_batch_job_resource_requests",
    "CreateBatchJobResourceRequestsCpus": ".create_batch_job_resource_requests_cpus",
    "CreateBatchJobResourceRequestsMemory": ".create_batch_job_resource_requests_memory",
    "CreateBatchJobResourceRequestsStorage": ".create_batch_job_resource_requests_storage",
    "CreateBatchJobV1Response": ".create_batch_job_v1response",
    "CreateChatCompletionResponse": ".create_chat_completion_response",
    "CreateChatCompletionResponseObject": ".create_chat_completion_response_object",
    "CreateChatCompletionStreamResponse": ".create_chat_completion_stream_response",
    "CreateChatCompletionStreamResponseObject": ".create_chat_completion_stream_response_object",
    "CreateCompletionResponse": ".create_completion_response",
    "CreateCompletionResponseObject": ".create_completion_response_object",
    "CreateDeepSpeedModelEndpointRequest": ".create_deep_speed_model_endpoint_request",
    "CreateDeepSpeedModelEndpointRequestCpus": ".create_deep_speed_model_endpoint_request_cpus",
    "CreateDeepSpeedModelEndpointRequestMemory": ".create_deep_speed_model_endpoint_request_memory",
    "CreateDeepSpeedModelEndpointRequestStorage": ".create_deep_speed_model_endpoint_request_storage",
    "CreateDockerImageBatchJobBundleV1Response": ".create_docker_image_batch_job_bundle_v1response",
    "CreateDockerImageBatchJobResourceRequests": ".create_docker_image_batch_job_resource_requests",
    "CreateDockerImageBatchJobResourceRequestsCpus": ".create_docker_image_batch_job_resource_requests_cpus",
    "CreateDockerImageBatchJobResourceRequestsMemory": ".create_docker_image_batch_job_resource_requests_memory",
    "CreateDockerImageBatchJobResourceRequestsStorage": ".create_docker_image_batch_job_resource_requests_storage",
    "CreateDockerImageBatchJobV1Response": ".create_docker_image_batch_job_v1response",
    "CreateFineTuneRequestHyperparametersValue": ".create_fine_tune_request_hyperparameters_value",
    "CreateFineTuneResponse": ".create_fine_tune_response",
    "CreateLightLlmModelEndpointRequest": ".create_light_llm_model_endpoint_request",
    "CreateLightLlmModelEndpointRequestCpus": ".create_light_llm_model_endpoint_request_cpus",
    "CreateLightLlmModelEndpointRequestMemory": ".create_light_llm_model_endpoint_request_memory",
    "CreateLightLlmModelEndpointRequestStorage": ".create_light_llm_model_endpoint_request_storage",
    "CreateLlmModelEndpointV1Request": ".create_llm_model_endpoint_v1request",
    "CreateLlmModelEndpointV1Request_Deepspeed": ".create_llm_model_endpoint_v1request",
    "CreateLlmModelEndpointV1Request_Lightllm": ".create_llm_model_endpoint_v1request",
    "CreateLlmModelEndpointV1Request_Sglang": ".create_llm_model_endpoint_v1request",
    "CreateLlmModelEndpointV1Request_TensorrtLlm": ".create_llm_model_endpoint_v1request",
    "CreateLlmModelEndpointV1Request_TextGenerationInference": ".create_llm_model_endpoint_v1request",
    "CreateLlmModelEndpointV1Request_Vllm": ".create_llm_model_endpoint_v1request",
    "CreateLlmModelEndpointV1Response": ".create_llm_model_endpoint_v1response",
    "CreateModelBundleV1Response": ".create_model_bundle_v1response",
    "CreateModelBundleV2RequestFlavor": ".create_model_bundle_v2request_flavor",
    "CreateModelBundleV2RequestFlavor_CloudpickleArtifact": ".create_model_bundle_v2request_flavor",
    "CreateModelBundleV2RequestFlavor_RunnableImage": ".create_model_bundle_v2request_flavor",
    "CreateModelBundleV2RequestFlavor_StreamingEnhancedRunnableImage": ".create_model_bundle_v2request_flavor",
    "CreateModelBundleV2RequestFlavor_TritonEnhancedRunnableImage": ".create_model_bundle_v2request_flavor",
    "CreateModelBundleV2RequestFlavor_ZipArtifact": ".create_model_bundle_v2request_flavor",
    "CreateModelBundleV2Response": ".create_model_bundle_v2response",
    "CreateModelEndpointV1RequestCpus": ".create_model_endpoint_v1request_cpus",
    "CreateModelEndpointV1RequestMemory": ".create_model_endpoint_v1request_memory",
    "CreateModelEndpointV1RequestStorage": ".create_model_endpoint_v1request_storage",
    "CreateModelEndpointV1Response": ".create_model_endpoint_v1response",
    "CreateSgLangModelEndpointRequest": ".create_sg_lang_model_endpoint_request",
    "CreateSgLangModelEndpointRequestCpus": ".create_sg_lang_model_endpoint_request_cpus",
    "CreateSgLangModelEndpointRequestMemory": ".create_sg_lang_model_endpoint_request_memory",
    "CreateSgLangModelEndpointRequestStorage": ".create_sg_lang_model_endpoint_request_storage",
    "CreateTensorRtllmModelEndpointRequest": ".create_tensor_rtllm_model_endpoint_request",
    "CreateTensorRtllmModelEndpointRequestCpus": ".create_tensor_rtllm_model_endpoint_request_cpus",
    "CreateTensorRtllmModelEndpointRequestMemory": ".create_tensor_rtllm_model_endpoint_request_memory",
    "CreateTensorRtllmModelEndpointRequestStorage": ".create_tensor_rtllm_model_endpoint_request_storage",
    "CreateTextGenerationInferenceModelEndpointRequest": ".create_text_generation_inference_model_endpoint_request",
    "CreateTextGenerationInferenceModelEndpointRequestCpus": ".create_text_generation_inference_model_endpoint_request_cpus",
    "CreateTextGenerationInferenceModelEndpointRequestMemory": ".create_text_generation_inference_model_endpoint_request_memory",
    "CreateTextGenerationInferenceModelEndpointRequestStorage": ".create_text_generation_inference_model_endpoint_request_storage",
    "CreateTriggerV1Response": ".create_trigger_v1response",
    "CreateVllmModelEndpointRequest": ".create_vllm_model_endpoint_request",
    "CreateVllmModelEndpointRequestCpus": ".create_vllm_model_endpoint_request_cpus",
    "CreateVllmModelEndpointRequestMemory": ".create_vllm_model_endpoint_request_memory",
    "CreateVllmModelEndpointRequestStorage": ".create_vllm_model_endpoint_request_storage",
    "CustomFramework": ".custom_framework",
    "DeleteFileResponse": ".delete_file_response",
    "DeleteLlmEndpointResponse": ".delete_llm_endpoint_response",
    "DeleteModelEndpointV1Response": ".delete_model_endpoint_v1response",
    "DeleteTriggerV1Response": ".delete_trigger_v1response",
    "DockerImageBatchJob": ".docker_image_batch_job",
    "DockerImageBatchJobBundleV1Response": ".docker_image_batch_job_bundle_v1response",
    "File": ".file",
    "FilteredChatCompletionV2Request": ".filtered_chat_completion_v2request",
    "FilteredChatCompletionV2RequestFunctionCall": ".filtered_chat_completion_v2request_function_call",
    "FilteredChatCompletionV2RequestFunctionCallZero": ".filtered_chat_completion_v2request_function_call_zero",
    "FilteredChatCompletionV2RequestResponseFormat": ".filtered_chat_completion_v2request_response_format",
    "FilteredChatCompletionV2RequestResponseFormat_JsonObject": ".filtered_chat_completion_v2request_response_format",
    "FilteredChatCompletionV2RequestResponseFormat_JsonSchema": ".filtered_chat_completion_v2request_response_format",
    "FilteredChatCompletionV2RequestResponseFormat_Text": ".filtered_chat_completion_v2request_response_format",
    "FilteredCompletionV2Request": ".filtered_completion_v2request",
    "FilteredCompletionV2RequestPrompt": ".filtered_completion_v2request_prompt",
    "FilteredCompletionV2RequestResponseFormat": ".filtered_completion_v2request_response_format",
    "FilteredCompletionV2RequestResponseFormat_JsonObject": ".filtered_completion_v2request_response_format",
    "FilteredCompletionV2RequestResponseFormat_JsonSchema": ".filtered_completion_v2request_response_format",
    "FilteredCompletionV2RequestResponseFormat_Text": ".filtered_completion_v2request_response_format",
    "Function1": ".function1",
    "Function2": ".function2",
    "Function3": ".function3",
    "FunctionCall": ".function_call",
    "FunctionCall2": ".function_call2",
    "FunctionObject": ".function_object",
    "FunctionParameters": ".function_parameters",
    "GetAsyncTaskV1Response": ".get_async_task_v1response",
    "GetBatchCompletionV2Response": ".get_batch_completion_v2response",
    "GetBatchJobV1Response": ".get_batch_job_v1response",
    "GetDockerImageBatchJobV1Response": ".get_docker_image_batch_job_v1response",
    "GetFileContentResponse": ".get_file_content_response",
    "GetFileResponse": ".get_file_response",
    "GetFineTuneEventsResponse": ".get_fine_tune_events_response",
    "GetFineTuneResponse": ".get_fine_tune_response",
    "GetLlmModelEndpointV1Response": ".get_llm_model_endpoint_v1response",
    "GetModelEndpointV1Response": ".get_model_endpoint_v1response",
    "GetTriggerV1Response": ".get_trigger_v1response",
    "GpuType": ".gpu_type",
    "HttpValidationError": ".http_validation_error",
    "ImageUrl": ".image_url",
    "ImageUrlDetail": ".image_url_detail",
    "InputAudio": ".input_audio",
    "InputAudioFormat": ".input_audio_format",
    "JsonSchema": ".json_schema",
    "ListDockerImageBatchJobBundleV1Response": ".list_docker_image_batch_job_bundle_v1response",
    "ListDockerImageBatchJobsV1Response": ".list_docker_image_batch_jobs_v1response",
    "ListFilesResponse": ".list_files_response",
    "ListFineTunesResponse": ".list_fine_tunes_response",
    "ListLlmModelEndpointsV1Response": ".list_llm_model_endpoints_v1response",
    "ListModelBundlesV1Response": ".list_model_bundles_v1response",
    "ListModelBundlesV2Response": ".list_model_bundles_v2response",
    "ListModelEndpointsV1Response": ".list_model_endpoints_v1response",
    "ListTriggersV1Response": ".list_triggers_v1response",
    "LlmFineTuneEvent": ".llm_fine_tune_event",
    "LlmInferenceFramework": ".llm_inference_framework",
    "LlmSource": ".llm_source",
    "Logprobs": ".logprobs",
    "Logprobs2": ".logprobs2",
    "Metadata": ".metadata",
    "ModelBundleEnvironmentParams": ".model_bundle_environment_params",
    "ModelBundleFrameworkType": ".model_bundle_framework_type",
    "ModelBundleOrderBy": ".model_bundle_order_by",
    "ModelBundlePackagingType": ".model_bundle_packaging_type",
    "ModelBundleV1Response": ".model_bundle_v1response",
    "ModelBundleV2Response": ".model_bundle_v2response",
    "ModelBundleV2ResponseFlavor": ".model_bundle_v2response_flavor",
    "ModelBundleV2ResponseFlavor_CloudpickleArtifact": ".model_bundle_v2response_flavor",
    "ModelBundleV2ResponseFlavor_RunnableImage": ".model_bundle_v2response_flavor",
    "ModelBundleV2ResponseFlavor_StreamingEnhancedRunnableImage": ".model_bundle_v2response_flavor",
    "ModelBundleV2ResponseFlavor_TritonEnhancedRunnableImage": ".model_bundle_v2response_flavor",
    "ModelBundleV2ResponseFlavor_ZipArtifact": ".model_bundle_v2response_flavor",
    "ModelDownloadResponse": ".model_download_response",
    "ModelEndpointDeploymentState": ".model_endpoint_deployment_state",
    "ModelEndpointOrderBy": ".model_endpoint_order_by",
    "ModelEndpointResourceState": ".model_endpoint_resource_state",
    "ModelEndpointResourceStateCpus": ".model_endpoint_resource_state_cpus",
    "ModelEndpointResourceStateMemory": ".model_endpoint_resource_state_memory",
    "ModelEndpointResourceStateStorage": ".model_endpoint_resource_state_storage",
    "ModelEndpointStatus": ".model_endpoint_status",
    "ModelEndpointType": ".model_endpoint_type",
    "ParallelToolCalls": ".parallel_tool_calls",
    "PredictionContent": ".prediction_content",
    "PredictionContentContent": ".prediction_content_content",
    "PredictionContentType": ".prediction_content_type",
    "Prompt": ".prompt",
    "Prompt1": ".prompt1",
    "Prompt1Item": ".prompt1item",
    "PromptTokensDetails": ".prompt_tokens_details",
    "PytorchFramework": ".pytorch_framework",
    "Quantization": ".quantization",
    "ReasoningEffort": ".reasoning_effort",
    "RequestSchema": ".request_schema",
    "ResponseFormatJsonObject": ".response_format_json_object",
    "ResponseFormatJsonSchema": ".response_format_json_schema",
    "ResponseFormatJsonSchemaSchema": ".response_format_json_schema_schema",
    "ResponseFormatText": ".response_format_text",
    "ResponseModalities": ".response_modalities",
    "ResponseModalitiesItem": ".response_modalities_item",
    "ResponseSchema": ".response_schema",
    "RestartModelEndpointV1Response": ".restart_model_endpoint_v1response",
    "RunnableImageFlavor": ".runnable_image_flavor",
    "RunnableImageFlavorProtocol": ".runnable_image_flavor_protocol",
    "ServiceTier": ".service_tier",
    "StopConfiguration": ".stop_configuration",
    "StopConfiguration1": ".stop_configuration1",
    "StreamError": ".stream_error",
    "StreamErrorContent": ".stream_error_content",
    "StreamingEnhancedRunnableImageFlavor": ".streaming_enhanced_runnable_image_flavor",
    "StreamingEnhancedRunnableImageFlavorProtocol": ".streaming_enhanced_runnable_image_flavor_protocol",
    "SyncEndpointPredictV1Request": ".sync_endpoint_predict_v1request",
    "SyncEndpointPredictV1Response": ".sync_endpoint_predict_v1response",
    "TaskStatus": ".task_status",
    "TensorflowFramework": ".tensorflow_framework",
    "TokenOutput": ".token_output",
    "ToolConfig": ".tool_config",
    "TopLogprob": ".top_logprob",
    "TritonEnhancedRunnableImageFlavor": ".triton_enhanced_runnable_image_flavor",
    "TritonEnhancedRunnableImageFlavorProtocol": ".triton_enhanced_runnable_image_flavor_protocol",
    "UpdateBatchCompletionsV2Response": ".update_batch_completions_v2response",
    "UpdateBatchJobV1Response": ".update_batch_job_v1response",
    "UpdateDeepSpeedModelEndpointRequest": ".update_deep_speed_model_endpoint_request",
    "UpdateDeepSpeedModelEndpointRequestCpus": ".update_deep_speed_model_endpoint_request_cpus",
    "UpdateDeepSpeedModelEndpointRequestMemory": ".update_deep_speed_model_endpoint_request_memory",
    "UpdateDeepSpeedModelEndpointRequestStorage": ".update_deep_speed_model_endpoint_request_storage",
    "UpdateDockerImageBatchJobV1Response": ".update_docker_image_batch_job_v1response",
    "UpdateLlmModelEndpointV1Request": ".update_llm_model_endpoint_v1request",
    "UpdateLlmModelEndpointV1Request_Deepspeed": ".update_llm_model_endpoint_v1request",
    "UpdateLlmModelEndpointV1Request_Sglang": ".update_llm_model_endpoint_v1request",
    "UpdateLlmModelEndpointV1Request_TextGenerationInference": ".update_llm_model_endpoint_v1request",
    "UpdateLlmModelEndpointV1Request_Vllm": ".update_llm_model_endpoint_v1request",
    "UpdateLlmModelEndpointV1Response": ".update_llm_model_endpoint_v1response",
    "UpdateModelEndpointV1RequestCpus": ".update_model_endpoint_v1request_cpus",
    "UpdateModelEndpointV1RequestMemory": ".update_model_endpoint_v1request_memory",
    "UpdateModelEndpointV1RequestStorage": ".update_model_endpoint_v1request_storage",
    "UpdateModelEndpointV1Response": ".update_model_endpoint_v1response",
    "UpdateSgLangModelEndpointRequest": ".update_sg_lang_model_endpoint_request",
    "UpdateSgLangModelEndpointRequestCpus": ".update_sg_lang_model_endpoint_request_cpus",
    "UpdateSgLangModelEndpointRequestMemory": ".update_sg_lang_model_endpoint_request_memory",
    "UpdateSgLangModelEndpointRequestStorage": ".update_sg_lang_model_endpoint_request_storage",
    "UpdateTextGenerationInferenceModelEndpointRequest": ".update_text_generation_inference_model_endpoint_request",
    "UpdateTextGenerationInferenceModelEndpointRequestCpus": ".update_text_generation_inference_model_endpoint_request_cpus",
    "UpdateTextGenerationInferenceModelEndpointRequestMemory": ".update_text_generation_inference_model_endpoint_request_memory",
    "UpdateTextGenerationInferenceModelEndpointRequestStorage": ".update_text_generation_inference_model_endpoint_request_storage",
    "UpdateTriggerV1Response": ".update_trigger_v1response",
    "UpdateVllmModelEndpointRequest": ".update_vllm_model_endpoint_request",
    "UpdateVllmModelEndpointRequestCpus": ".update_vllm_model_endpoint_request_cpus",
    "UpdateVllmModelEndpointRequestMemory": ".update_vllm_model_endpoint_request_memory",
    "UpdateVllmModelEndpointRequestStorage": ".update_vllm_model_endpoint_request_storage",
    "UploadFileResponse": ".upload_file_response",
    "UrlCitation": ".url_citation",
    "UserLocation": ".user_location",
    "UserLocationType": ".user_location_type",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "VoiceIdsShared": ".voice_ids_shared",
    "VoiceIdsSharedOne": ".voice_ids_shared_one",
    "WebSearchContextSize": ".web_search_context_size",
    "WebSearchLocation": ".web_search_location",
    "WebSearchOptions": ".web_search_options",
    "ZipArtifactFlavor": ".zip_artifact_flavor",
    "ZipArtifactFlavorFramework": ".zip_artifact_flavor_framework",
    "ZipArtifactFlavorFramework_CustomBaseImage": ".zip_artifact_flavor_framework",
    "ZipArtifactFlavorFramework_Pytorch": ".zip_artifact_flavor_framework",
    "ZipArtifactFlavorFramework_Tensorflow": ".zip_artifact_flavor_framework",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Annotation",
    "AnnotationType",
    "Audio",
    "Audio1",
    "Audio2",
    "Audio2Format",
    "BatchCompletionsJob",
    "BatchCompletionsJobStatus",
    "BatchCompletionsModelConfig",
    "BatchJobSerializationFormat",
    "BatchJobStatus",
    "CallbackAuth",
    "CallbackAuth_Basic",
    "CallbackAuth_Mtls",
    "CallbackBasicAuth",
    "CallbackmTlsAuth",
    "CancelBatchCompletionsV2Response",
    "CancelFineTuneResponse",
    "ChatCompletionFunctionCallOption",
    "ChatCompletionFunctions",
    "ChatCompletionMessageToolCall",
    "ChatCompletionMessageToolCallChunk",
    "ChatCompletionMessageToolCallChunkType",
    "ChatCompletionMessageToolCallType",
    "ChatCompletionMessageToolCallsInput",
    "ChatCompletionMessageToolCallsOutput",
    "ChatCompletionNamedToolChoice",
    "ChatCompletionNamedToolChoiceType",
    "ChatCompletionRequestAssistantMessage",
    "ChatCompletionRequestAssistantMessageContent",
    "ChatCompletionRequestAssistantMessageContentPart",
    "ChatCompletionRequestAssistantMessageContentPart_Refusal",
    "ChatCompletionRequestAssistantMessageContentPart_Text",
    "ChatCompletionRequestDeveloperMessage",
    "ChatCompletionRequestDeveloperMessageContent",
    "ChatCompletionRequestFunctionMessage",
    "ChatCompletionRequestMessage",
    "ChatCompletionRequestMessageContentPartAudio",
    "ChatCompletionRequestMessageContentPartFile",
    "ChatCompletionRequestMessageContentPartImage",
    "ChatCompletionRequestMessageContentPartRefusal",
    "ChatCompletionRequestMessageContentPartText",
    "ChatCompletionRequestMessageContentPartTextType",
    "ChatCompletionRequestMessage_Assistant",
    "ChatCompletionRequestMessage_Developer",
    "ChatCompletionRequestMessage_Function",
    "ChatCompletionRequestMessage_System",
    "ChatCompletionRequestMessage_Tool",
    "ChatCompletionRequestMessage_User",
    "ChatCompletionRequestSystemMessage",
    "ChatCompletionRequestSystemMessageContent",
    "ChatCompletionRequestSystemMessageContentPart",
    "ChatCompletionRequestToolMessage",
    "ChatCompletionRequestToolMessageContent",
    "ChatCompletionRequestToolMessageContentPart",
    "ChatCompletionRequestUserMessage",
    "ChatCompletionRequestUserMessageContent",
    "ChatCompletionRequestUserMessageContentPart",
    "ChatCompletionRequestUserMessageContentPart_File",
    "ChatCompletionRequestUserMessageContentPart_ImageUrl",
    "ChatCompletionRequestUserMessageContentPart_InputAudio",
    "ChatCompletionRequestUserMessageContentPart_Text",
    "ChatCompletionResponseMessage",
    "ChatCompletionResponseMessageRole",
    "ChatCompletionStreamOptions",
    "ChatCompletionStreamResponseDelta",
    "ChatCompletionStreamResponseDeltaRole",
    "ChatCompletionTokenLogprob",
    "ChatCompletionTool",
    "ChatCompletionToolChoiceOption",
    "ChatCompletionToolChoiceOptionZero",
    "ChatCompletionToolType",
    "ChatCompletionV2ChatCompletionsPostResponse",
    "ChatCompletionV2RequestFunctionCall",
    "ChatCompletionV2RequestFunctionCallZero",
    "ChatCompletionV2RequestResponseFormat",
    "ChatCompletionV2RequestResponseFormat_JsonObject",
    "ChatCompletionV2RequestResponseFormat_JsonSchema",
    "ChatCompletionV2RequestResponseFormat_Text",
    "ChatCompletionV2StreamErrorChunk",
    "Choice",
    "Choice1",
    "Choice1FinishReason",
    "Choice2",
    "Choice2FinishReason",
    "ChoiceFinishReason",
    "CloudpickleArtifactFlavor",
    "CloudpickleArtifactFlavorFramework",
    "CloudpickleArtifactFlavorFramework_CustomBaseImage",
    "CloudpickleArtifactFlavorFramework_Pytorch",
    "CloudpickleArtifactFlavorFramework_Tensorflow",
    "CompletionOutput",
    "CompletionStreamOutput",
    "CompletionStreamV1Response",
    "CompletionSyncV1Response",
    "CompletionTokensDetails",
    "CompletionUsage",
    "CompletionV2CompletionsPostResponse",
    "CompletionV2RequestPrompt",
    "CompletionV2RequestResponseFormat",
    "CompletionV2RequestResponseFormat_JsonObject",
    "CompletionV2RequestResponseFormat_JsonSchema",
    "CompletionV2RequestResponseFormat_Text",
    "CompletionV2StreamErrorChunk",
    "Content",
    "Content1",
    "Content2",
    "Content3",
    "Content4",
    "Content8",
    "CreateAsyncTaskV1Response",
    "CreateBatchCompletionsV1ModelConfig",
    "CreateBatchCompletionsV1RequestContent",
    "CreateBatchCompletionsV1RequestCpus",
    "CreateBatchCompletionsV1RequestMemory",
    "CreateBatchCompletionsV1RequestStorage",
    "CreateBatchCompletionsV1Response",
    "CreateBatchCompletionsV2RequestContent",
    "CreateBatchCompletionsV2RequestCpus",
    "CreateBatchCompletionsV2RequestMemory",
    "CreateBatchCompletionsV2RequestStorage",
    "CreateBatchJobResourceRequests",
    "CreateBatchJobResourceRequestsCpus",
    "CreateBatchJobResourceRequestsMemory",
    "CreateBatchJobResourceRequestsStorage",
    "CreateBatchJobV1Response",
    "CreateChatCompletionResponse",
    "CreateChatCompletionResponseObject",
    "CreateChatCompletionStreamResponse",
    "CreateChatCompletionStreamResponseObject",
    "CreateCompletionResponse",
    "CreateCompletionResponseObject",
    "CreateDeepSpeedModelEndpointRequest",
    "CreateDeepSpeedModelEndpointRequestCpus",
    "CreateDeepSpeedModelEndpointRequestMemory",
    "CreateDeepSpeedModelEndpointRequestStorage",
    "CreateDockerImageBatchJobBundleV1Response",
    "CreateDockerImageBatchJobResourceRequests",
    "CreateDockerImageBatchJobResourceRequestsCpus",
    "CreateDockerImageBatchJobResourceRequestsMemory",
    "CreateDockerImageBatchJobResourceRequestsStorage",
    "CreateDockerImageBatchJobV1Response",
    "CreateFineTuneRequestHyperparametersValue",
    "CreateFineTuneResponse",
    "CreateLightLlmModelEndpointRequest",
    "CreateLightLlmModelEndpointRequestCpus",
    "CreateLightLlmModelEndpointRequestMemory",
    "CreateLightLlmModelEndpointRequestStorage",
    "CreateLlmModelEndpointV1Request",
    "CreateLlmModelEndpointV1Request_Deepspeed",
    "CreateLlmModelEndpointV1Request_Lightllm",
    "CreateLlmModelEndpointV1Request_Sglang",
    "CreateLlmModelEndpointV1Request_TensorrtLlm",
    "CreateLlmModelEndpointV1Request_TextGenerationInference",
    "CreateLlmModelEndpointV1Request_Vllm",
    "CreateLlmModelEndpointV1Response",
    "CreateModelBundleV1Response",
    "CreateModelBundleV2RequestFlavor",
    "CreateModelBundleV2RequestFlavor_CloudpickleArtifact",
    "CreateModelBundleV2RequestFlavor_RunnableImage",
    "CreateModelBundleV2RequestFlavor_StreamingEnhancedRunnableImage",
    "CreateModelBundleV2RequestFlavor_TritonEnhancedRunnableImage",
    "CreateModelBundleV2RequestFlavor_ZipArtifact",
    "CreateModelBundleV2Response",
    "CreateModelEndpointV1RequestCpus",
    "CreateModelEndpointV1RequestMemory",
    "CreateModelEndpointV1RequestStorage",
    "CreateModelEndpointV1Response",
    "CreateSgLangModelEndpointRequest",
    "CreateSgLangModelEndpointRequestCpus",
    "CreateSgLangModelEndpointRequestMemory",
    "CreateSgLangModelEndpointRequestStorage",
    "CreateTensorRtllmModelEndpointRequest",
    "CreateTensorRtllmModelEndpointRequestCpus",
    "CreateTensorRtllmModelEndpointRequestMemory",
    "CreateTensorRtllmModelEndpointRequestStorage",
    "CreateTextGenerationInferenceModelEndpointRequest",
    "CreateTextGenerationInferenceModelEndpointRequestCpus",
    "CreateTextGenerationInferenceModelEndpointRequestMemory",
    "CreateTextGenerationInferenceModelEndpointRequestStorage",
    "CreateTriggerV1Response",
    "CreateVllmModelEndpointRequest",
    "CreateVllmModelEndpointRequestCpus",
    "CreateVllmModelEndpointRequestMemory",
    "CreateVllmModelEndpointRequestStorage",
    "CustomFramework",
    "DeleteFileResponse",
    "DeleteLlmEndpointResponse",
    "DeleteModelEndpointV1Response",
    "DeleteTriggerV1Response",
    "DockerImageBatchJob",
    "DockerImageBatchJobBundleV1Response",
    "File",
    "FilteredChatCompletionV2Request",
    "FilteredChatCompletionV2RequestFunctionCall",
    "FilteredChatCompletionV2RequestFunctionCallZero",
    "FilteredChatCompletionV2RequestResponseFormat",
    "FilteredChatCompletionV2RequestResponseFormat_JsonObject",
    "FilteredChatCompletionV2RequestResponseFormat_JsonSchema",
    "FilteredChatCompletionV2RequestResponseFormat_Text",
    "FilteredCompletionV2Request",
    "FilteredCompletionV2RequestPrompt",
    "FilteredCompletionV2RequestResponseFormat",
    "FilteredCompletionV2RequestResponseFormat_JsonObject",
    "FilteredCompletionV2RequestResponseFormat_JsonSchema",
    "FilteredCompletionV2RequestResponseFormat_Text",
    "Function1",
    "Function2",
    "Function3",
    "FunctionCall",
    "FunctionCall2",
    "FunctionObject",
    "FunctionParameters",
    "GetAsyncTaskV1Response",
    "GetBatchCompletionV2Response",
    "GetBatchJobV1Response",
    "GetDockerImageBatchJobV1Response",
    "GetFileContentResponse",
    "GetFileResponse",
    "GetFineTuneEventsResponse",
    "GetFineTuneResponse",
    "GetLlmModelEndpointV1Response",
    "GetModelEndpointV1Response",
    "GetTriggerV1Response",
    "GpuType",
    "HttpValidationError",
    "ImageUrl",
    "ImageUrlDetail",
    "InputAudio",
    "InputAudioFormat",
    "JsonSchema",
    "ListDockerImageBatchJobBundleV1Response",
    "ListDockerImageBatchJobsV1Response",
    "ListFilesResponse",
    "ListFineTunesResponse",
    "ListLlmModelEndpointsV1Response",
    "ListModelBundlesV1Response",
    "ListModelBundlesV2Response",
    "ListModelEndpointsV1Response",
    "ListTriggersV1Response",
    "LlmFineTuneEvent",
    "LlmInferenceFramework",
    "LlmSource",
    "Logprobs",
    "Logprobs2",
    "Metadata",
    "ModelBundleEnvironmentParams",
    "ModelBundleFrameworkType",
    "ModelBundleOrderBy",
    "ModelBundlePackagingType",
    "ModelBundleV1Response",
    "ModelBundleV2Response",
    "ModelBundleV2ResponseFlavor",
    "ModelBundleV2ResponseFlavor_CloudpickleArtifact",
    "ModelBundleV2ResponseFlavor_RunnableImage",
    "ModelBundleV2ResponseFlavor_StreamingEnhancedRunnableImage",
    "ModelBundleV2ResponseFlavor_TritonEnhancedRunnableImage",
    "ModelBundleV2ResponseFlavor_ZipArtifact",
    "ModelDownloadResponse",
    "ModelEndpointDeploymentState",
    "ModelEndpointOrderBy",
    "ModelEndpointResourceState",
    "ModelEndpointResourceStateCpus",
    "ModelEndpointResourceStateMemory",
    "ModelEndpointResourceStateStorage",
    "ModelEndpointStatus",
    "ModelEndpointType",
    "ParallelToolCalls",
    "PredictionContent",
    "PredictionContentContent",
    "PredictionContentType",
    "Prompt",
    "Prompt1",
    "Prompt1Item",
    "PromptTokensDetails",
    "PytorchFramework",
    "Quantization",
    "ReasoningEffort",
    "RequestSchema",
    "ResponseFormatJsonObject",
    "ResponseFormatJsonSchema",
    "ResponseFormatJsonSchemaSchema",
    "ResponseFormatText",
    "ResponseModalities",
    "ResponseModalitiesItem",
    "ResponseSchema",
    "RestartModelEndpointV1Response",
    "RunnableImageFlavor",
    "RunnableImageFlavorProtocol",
    "ServiceTier",
    "StopConfiguration",
    "StopConfiguration1",
    "StreamError",
    "StreamErrorContent",
    "StreamingEnhancedRunnableImageFlavor",
    "StreamingEnhancedRunnableImageFlavorProtocol",
    "SyncEndpointPredictV1Request",
    "SyncEndpointPredictV1Response",
    "TaskStatus",
    "TensorflowFramework",
    "TokenOutput",
    "ToolConfig",
    "TopLogprob",
    "TritonEnhancedRunnableImageFlavor",
    "TritonEnhancedRunnableImageFlavorProtocol",
    "UpdateBatchCompletionsV2Response",
    "UpdateBatchJobV1Response",
    "UpdateDeepSpeedModelEndpointRequest",
    "UpdateDeepSpeedModelEndpointRequestCpus",
    "UpdateDeepSpeedModelEndpointRequestMemory",
    "UpdateDeepSpeedModelEndpointRequestStorage",
    "UpdateDockerImageBatchJobV1Response",
    "UpdateLlmModelEndpointV1Request",
    "UpdateLlmModelEndpointV1Request_Deepspeed",
    "UpdateLlmModelEndpointV1Request_Sglang",
    "UpdateLlmModelEndpointV1Request_TextGenerationInference",
    "UpdateLlmModelEndpointV1Request_Vllm",
    "UpdateLlmModelEndpointV1Response",
    "UpdateModelEndpointV1RequestCpus",
    "UpdateModelEndpointV1RequestMemory",
    "UpdateModelEndpointV1RequestStorage",
    "UpdateModelEndpointV1Response",
    "UpdateSgLangModelEndpointRequest",
    "UpdateSgLangModelEndpointRequestCpus",
    "UpdateSgLangModelEndpointRequestMemory",
    "UpdateSgLangModelEndpointRequestStorage",
    "UpdateTextGenerationInferenceModelEndpointRequest",
    "UpdateTextGenerationInferenceModelEndpointRequestCpus",
    "UpdateTextGenerationInferenceModelEndpointRequestMemory",
    "UpdateTextGenerationInferenceModelEndpointRequestStorage",
    "UpdateTriggerV1Response",
    "UpdateVllmModelEndpointRequest",
    "UpdateVllmModelEndpointRequestCpus",
    "UpdateVllmModelEndpointRequestMemory",
    "UpdateVllmModelEndpointRequestStorage",
    "UploadFileResponse",
    "UrlCitation",
    "UserLocation",
    "UserLocationType",
    "ValidationError",
    "ValidationErrorLocItem",
    "VoiceIdsShared",
    "VoiceIdsSharedOne",
    "WebSearchContextSize",
    "WebSearchLocation",
    "WebSearchOptions",
    "ZipArtifactFlavor",
    "ZipArtifactFlavorFramework",
    "ZipArtifactFlavorFramework_CustomBaseImage",
    "ZipArtifactFlavorFramework_Pytorch",
    "ZipArtifactFlavorFramework_Tensorflow",
]
