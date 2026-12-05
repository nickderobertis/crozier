



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .admin_api_key import AdminApiKey
    from .admin_api_key_owner import AdminApiKeyOwner
    from .admin_api_keys_delete_response import AdminApiKeysDeleteResponse
    from .admin_api_keys_list_request_order import AdminApiKeysListRequestOrder
    from .api_key_list import ApiKeyList
    from .assistant_object import AssistantObject
    from .assistant_object_object import AssistantObjectObject
    from .assistant_object_response_format import AssistantObjectResponseFormat
    from .assistant_object_response_format_zero import AssistantObjectResponseFormatZero
    from .assistant_object_tool_resources import AssistantObjectToolResources
    from .assistant_object_tool_resources_code_interpreter import AssistantObjectToolResourcesCodeInterpreter
    from .assistant_object_tool_resources_file_search import AssistantObjectToolResourcesFileSearch
    from .assistant_object_tools_item import (
        AssistantObjectToolsItem,
        AssistantObjectToolsItem_CodeInterpreter,
        AssistantObjectToolsItem_FileSearch,
        AssistantObjectToolsItem_Function,
    )
    from .assistant_stream_event import AssistantStreamEvent
    from .assistant_supported_models import AssistantSupportedModels
    from .assistant_tools_code import AssistantToolsCode
    from .assistant_tools_file_search import AssistantToolsFileSearch
    from .assistant_tools_file_search_file_search import AssistantToolsFileSearchFileSearch
    from .assistant_tools_file_search_type_only import AssistantToolsFileSearchTypeOnly
    from .assistant_tools_function import AssistantToolsFunction
    from .assistants_api_response_format_option import AssistantsApiResponseFormatOption
    from .assistants_api_response_format_option_zero import AssistantsApiResponseFormatOptionZero
    from .assistants_api_tool_choice_option import AssistantsApiToolChoiceOption
    from .assistants_api_tool_choice_option_zero import AssistantsApiToolChoiceOptionZero
    from .assistants_named_tool_choice import AssistantsNamedToolChoice
    from .assistants_named_tool_choice_function import AssistantsNamedToolChoiceFunction
    from .assistants_named_tool_choice_type import AssistantsNamedToolChoiceType
    from .audio_response_format import AudioResponseFormat
    from .audit_log import AuditLog
    from .audit_log_actor import AuditLogActor
    from .audit_log_actor_api_key import AuditLogActorApiKey
    from .audit_log_actor_api_key_type import AuditLogActorApiKeyType
    from .audit_log_actor_service_account import AuditLogActorServiceAccount
    from .audit_log_actor_session import AuditLogActorSession
    from .audit_log_actor_type import AuditLogActorType
    from .audit_log_actor_user import AuditLogActorUser
    from .audit_log_api_key_created import AuditLogApiKeyCreated
    from .audit_log_api_key_created_data import AuditLogApiKeyCreatedData
    from .audit_log_api_key_deleted import AuditLogApiKeyDeleted
    from .audit_log_api_key_updated import AuditLogApiKeyUpdated
    from .audit_log_api_key_updated_changes_requested import AuditLogApiKeyUpdatedChangesRequested
    from .audit_log_event_type import AuditLogEventType
    from .audit_log_invite_accepted import AuditLogInviteAccepted
    from .audit_log_invite_deleted import AuditLogInviteDeleted
    from .audit_log_invite_sent import AuditLogInviteSent
    from .audit_log_invite_sent_data import AuditLogInviteSentData
    from .audit_log_login_failed import AuditLogLoginFailed
    from .audit_log_logout_failed import AuditLogLogoutFailed
    from .audit_log_organization_updated import AuditLogOrganizationUpdated
    from .audit_log_organization_updated_changes_requested import AuditLogOrganizationUpdatedChangesRequested
    from .audit_log_organization_updated_changes_requested_settings import (
        AuditLogOrganizationUpdatedChangesRequestedSettings,
    )
    from .audit_log_project import AuditLogProject
    from .audit_log_project_archived import AuditLogProjectArchived
    from .audit_log_project_created import AuditLogProjectCreated
    from .audit_log_project_created_data import AuditLogProjectCreatedData
    from .audit_log_project_updated import AuditLogProjectUpdated
    from .audit_log_project_updated_changes_requested import AuditLogProjectUpdatedChangesRequested
    from .audit_log_rate_limit_deleted import AuditLogRateLimitDeleted
    from .audit_log_rate_limit_updated import AuditLogRateLimitUpdated
    from .audit_log_rate_limit_updated_changes_requested import AuditLogRateLimitUpdatedChangesRequested
    from .audit_log_service_account_created import AuditLogServiceAccountCreated
    from .audit_log_service_account_created_data import AuditLogServiceAccountCreatedData
    from .audit_log_service_account_deleted import AuditLogServiceAccountDeleted
    from .audit_log_service_account_updated import AuditLogServiceAccountUpdated
    from .audit_log_service_account_updated_changes_requested import AuditLogServiceAccountUpdatedChangesRequested
    from .audit_log_user_added import AuditLogUserAdded
    from .audit_log_user_added_data import AuditLogUserAddedData
    from .audit_log_user_deleted import AuditLogUserDeleted
    from .audit_log_user_updated import AuditLogUserUpdated
    from .audit_log_user_updated_changes_requested import AuditLogUserUpdatedChangesRequested
    from .auto_chunking_strategy_request_param import AutoChunkingStrategyRequestParam
    from .batch import Batch
    from .batch_errors import BatchErrors
    from .batch_errors_data_item import BatchErrorsDataItem
    from .batch_object import BatchObject
    from .batch_request_counts import BatchRequestCounts
    from .batch_request_input import BatchRequestInput
    from .batch_request_input_method import BatchRequestInputMethod
    from .batch_request_output import BatchRequestOutput
    from .batch_request_output_error import BatchRequestOutputError
    from .batch_request_output_response import BatchRequestOutputResponse
    from .batch_status import BatchStatus
    from .cancel_upload_request import CancelUploadRequest
    from .chat_completion_function_call_option import ChatCompletionFunctionCallOption
    from .chat_completion_message_tool_call import ChatCompletionMessageToolCall
    from .chat_completion_message_tool_call_chunk import ChatCompletionMessageToolCallChunk
    from .chat_completion_message_tool_call_chunk_function import ChatCompletionMessageToolCallChunkFunction
    from .chat_completion_message_tool_call_chunk_type import ChatCompletionMessageToolCallChunkType
    from .chat_completion_message_tool_call_function import ChatCompletionMessageToolCallFunction
    from .chat_completion_message_tool_call_type import ChatCompletionMessageToolCallType
    from .chat_completion_message_tool_calls import ChatCompletionMessageToolCalls
    from .chat_completion_modalities import ChatCompletionModalities
    from .chat_completion_modalities_item import ChatCompletionModalitiesItem
    from .chat_completion_named_tool_choice import ChatCompletionNamedToolChoice
    from .chat_completion_named_tool_choice_function import ChatCompletionNamedToolChoiceFunction
    from .chat_completion_named_tool_choice_type import ChatCompletionNamedToolChoiceType
    from .chat_completion_request_assistant_message import ChatCompletionRequestAssistantMessage
    from .chat_completion_request_assistant_message_audio import ChatCompletionRequestAssistantMessageAudio
    from .chat_completion_request_assistant_message_content import ChatCompletionRequestAssistantMessageContent
    from .chat_completion_request_assistant_message_content_part import (
        ChatCompletionRequestAssistantMessageContentPart,
        ChatCompletionRequestAssistantMessageContentPart_Refusal,
        ChatCompletionRequestAssistantMessageContentPart_Text,
    )
    from .chat_completion_request_assistant_message_role import ChatCompletionRequestAssistantMessageRole
    from .chat_completion_request_developer_message import ChatCompletionRequestDeveloperMessage
    from .chat_completion_request_developer_message_content import ChatCompletionRequestDeveloperMessageContent
    from .chat_completion_request_message import (
        ChatCompletionRequestMessage,
        ChatCompletionRequestMessage_Assistant,
        ChatCompletionRequestMessage_Developer,
        ChatCompletionRequestMessage_System,
        ChatCompletionRequestMessage_Tool,
        ChatCompletionRequestMessage_User,
    )
    from .chat_completion_request_message_content_part_audio import ChatCompletionRequestMessageContentPartAudio
    from .chat_completion_request_message_content_part_audio_input_audio import (
        ChatCompletionRequestMessageContentPartAudioInputAudio,
    )
    from .chat_completion_request_message_content_part_audio_input_audio_format import (
        ChatCompletionRequestMessageContentPartAudioInputAudioFormat,
    )
    from .chat_completion_request_message_content_part_image import ChatCompletionRequestMessageContentPartImage
    from .chat_completion_request_message_content_part_image_image_url import (
        ChatCompletionRequestMessageContentPartImageImageUrl,
    )
    from .chat_completion_request_message_content_part_image_image_url_detail import (
        ChatCompletionRequestMessageContentPartImageImageUrlDetail,
    )
    from .chat_completion_request_message_content_part_refusal import ChatCompletionRequestMessageContentPartRefusal
    from .chat_completion_request_message_content_part_text import ChatCompletionRequestMessageContentPartText
    from .chat_completion_request_message_content_part_text_type import ChatCompletionRequestMessageContentPartTextType
    from .chat_completion_request_system_message import ChatCompletionRequestSystemMessage
    from .chat_completion_request_system_message_content import ChatCompletionRequestSystemMessageContent
    from .chat_completion_request_system_message_content_part import ChatCompletionRequestSystemMessageContentPart
    from .chat_completion_request_system_message_role import ChatCompletionRequestSystemMessageRole
    from .chat_completion_request_tool_message import ChatCompletionRequestToolMessage
    from .chat_completion_request_tool_message_content import ChatCompletionRequestToolMessageContent
    from .chat_completion_request_tool_message_content_part import ChatCompletionRequestToolMessageContentPart
    from .chat_completion_request_tool_message_role import ChatCompletionRequestToolMessageRole
    from .chat_completion_request_user_message import ChatCompletionRequestUserMessage
    from .chat_completion_request_user_message_content import ChatCompletionRequestUserMessageContent
    from .chat_completion_request_user_message_content_part import (
        ChatCompletionRequestUserMessageContentPart,
        ChatCompletionRequestUserMessageContentPart_ImageUrl,
        ChatCompletionRequestUserMessageContentPart_InputAudio,
        ChatCompletionRequestUserMessageContentPart_Text,
    )
    from .chat_completion_request_user_message_role import ChatCompletionRequestUserMessageRole
    from .chat_completion_response_message import ChatCompletionResponseMessage
    from .chat_completion_response_message_audio import ChatCompletionResponseMessageAudio
    from .chat_completion_response_message_role import ChatCompletionResponseMessageRole
    from .chat_completion_role import ChatCompletionRole
    from .chat_completion_stream_options import ChatCompletionStreamOptions
    from .chat_completion_stream_response_delta import ChatCompletionStreamResponseDelta
    from .chat_completion_stream_response_delta_role import ChatCompletionStreamResponseDeltaRole
    from .chat_completion_token_logprob import ChatCompletionTokenLogprob
    from .chat_completion_token_logprob_top_logprobs_item import ChatCompletionTokenLogprobTopLogprobsItem
    from .chat_completion_tool import ChatCompletionTool
    from .chat_completion_tool_choice_option import ChatCompletionToolChoiceOption
    from .chat_completion_tool_choice_option_zero import ChatCompletionToolChoiceOptionZero
    from .chat_completion_tool_type import ChatCompletionToolType
    from .chunking_strategy_request_param import (
        ChunkingStrategyRequestParam,
        ChunkingStrategyRequestParam_Auto,
        ChunkingStrategyRequestParam_Static,
    )
    from .completion_usage import CompletionUsage
    from .completion_usage_completion_tokens_details import CompletionUsageCompletionTokensDetails
    from .completion_usage_prompt_tokens_details import CompletionUsagePromptTokensDetails
    from .costs_result import CostsResult
    from .costs_result_amount import CostsResultAmount
    from .create_chat_completion_function_response import CreateChatCompletionFunctionResponse
    from .create_chat_completion_function_response_choices_item import CreateChatCompletionFunctionResponseChoicesItem
    from .create_chat_completion_function_response_choices_item_finish_reason import (
        CreateChatCompletionFunctionResponseChoicesItemFinishReason,
    )
    from .create_chat_completion_function_response_object import CreateChatCompletionFunctionResponseObject
    from .create_chat_completion_image_response import CreateChatCompletionImageResponse
    from .create_chat_completion_response import CreateChatCompletionResponse
    from .create_chat_completion_response_choices_item import CreateChatCompletionResponseChoicesItem
    from .create_chat_completion_response_choices_item_finish_reason import (
        CreateChatCompletionResponseChoicesItemFinishReason,
    )
    from .create_chat_completion_response_choices_item_logprobs import CreateChatCompletionResponseChoicesItemLogprobs
    from .create_chat_completion_response_object import CreateChatCompletionResponseObject
    from .create_chat_completion_response_service_tier import CreateChatCompletionResponseServiceTier
    from .create_chat_completion_stream_response import CreateChatCompletionStreamResponse
    from .create_chat_completion_stream_response_choices_item import CreateChatCompletionStreamResponseChoicesItem
    from .create_chat_completion_stream_response_choices_item_finish_reason import (
        CreateChatCompletionStreamResponseChoicesItemFinishReason,
    )
    from .create_chat_completion_stream_response_choices_item_logprobs import (
        CreateChatCompletionStreamResponseChoicesItemLogprobs,
    )
    from .create_chat_completion_stream_response_object import CreateChatCompletionStreamResponseObject
    from .create_chat_completion_stream_response_service_tier import CreateChatCompletionStreamResponseServiceTier
    from .create_chat_completion_stream_response_usage import CreateChatCompletionStreamResponseUsage
    from .create_completion_response import CreateCompletionResponse
    from .create_completion_response_choices_item import CreateCompletionResponseChoicesItem
    from .create_completion_response_choices_item_finish_reason import CreateCompletionResponseChoicesItemFinishReason
    from .create_completion_response_choices_item_logprobs import CreateCompletionResponseChoicesItemLogprobs
    from .create_completion_response_object import CreateCompletionResponseObject
    from .create_embedding_response import CreateEmbeddingResponse
    from .create_embedding_response_object import CreateEmbeddingResponseObject
    from .create_embedding_response_usage import CreateEmbeddingResponseUsage
    from .create_message_request import CreateMessageRequest
    from .create_message_request_attachments_item import CreateMessageRequestAttachmentsItem
    from .create_message_request_attachments_item_tools_item import (
        CreateMessageRequestAttachmentsItemToolsItem,
        CreateMessageRequestAttachmentsItemToolsItem_CodeInterpreter,
        CreateMessageRequestAttachmentsItemToolsItem_FileSearch,
    )
    from .create_message_request_content import CreateMessageRequestContent
    from .create_message_request_content_one_item import (
        CreateMessageRequestContentOneItem,
        CreateMessageRequestContentOneItem_ImageFile,
        CreateMessageRequestContentOneItem_ImageUrl,
        CreateMessageRequestContentOneItem_Text,
    )
    from .create_message_request_role import CreateMessageRequestRole
    from .create_moderation_response import CreateModerationResponse
    from .create_moderation_response_results_item import CreateModerationResponseResultsItem
    from .create_moderation_response_results_item_categories import CreateModerationResponseResultsItemCategories
    from .create_moderation_response_results_item_category_applied_input_types import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypes,
    )
    from .create_moderation_response_results_item_category_applied_input_types_harassment_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesHarassmentItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_harassment_threatening_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesHarassmentThreateningItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_hate_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesHateItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_hate_threatening_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesHateThreateningItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_illicit_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesIllicitItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_illicit_violent_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesIllicitViolentItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_self_harm_instructions_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmInstructionsItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_self_harm_intent_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmIntentItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_self_harm_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_sexual_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_sexual_minors_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualMinorsItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_violence_graphic_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceGraphicItem,
    )
    from .create_moderation_response_results_item_category_applied_input_types_violence_item import (
        CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceItem,
    )
    from .create_moderation_response_results_item_category_scores import (
        CreateModerationResponseResultsItemCategoryScores,
    )
    from .create_thread_request import CreateThreadRequest
    from .create_thread_request_tool_resources import CreateThreadRequestToolResources
    from .create_thread_request_tool_resources_code_interpreter import CreateThreadRequestToolResourcesCodeInterpreter
    from .create_thread_request_tool_resources_file_search import CreateThreadRequestToolResourcesFileSearch
    from .create_thread_request_tool_resources_file_search_vector_stores_item import (
        CreateThreadRequestToolResourcesFileSearchVectorStoresItem,
    )
    from .create_thread_request_tool_resources_file_search_vector_stores_item_chunking_strategy import (
        CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy,
        CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Auto,
        CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Static,
    )
    from .create_thread_request_tool_resources_file_search_vector_stores_item_chunking_strategy_auto import (
        CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyAuto,
    )
    from .create_thread_request_tool_resources_file_search_vector_stores_item_chunking_strategy_static import (
        CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStatic,
    )
    from .create_thread_request_tool_resources_file_search_vector_stores_item_chunking_strategy_static_static import (
        CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStaticStatic,
    )
    from .create_transcription_response_json import CreateTranscriptionResponseJson
    from .create_transcription_response_verbose_json import CreateTranscriptionResponseVerboseJson
    from .create_translation_response_json import CreateTranslationResponseJson
    from .create_translation_response_verbose_json import CreateTranslationResponseVerboseJson
    from .default_project_error_response import DefaultProjectErrorResponse
    from .delete_assistant_response import DeleteAssistantResponse
    from .delete_assistant_response_object import DeleteAssistantResponseObject
    from .delete_file_response import DeleteFileResponse
    from .delete_file_response_object import DeleteFileResponseObject
    from .delete_message_response import DeleteMessageResponse
    from .delete_message_response_object import DeleteMessageResponseObject
    from .delete_model_response import DeleteModelResponse
    from .delete_thread_response import DeleteThreadResponse
    from .delete_thread_response_object import DeleteThreadResponseObject
    from .delete_vector_store_file_response import DeleteVectorStoreFileResponse
    from .delete_vector_store_file_response_object import DeleteVectorStoreFileResponseObject
    from .delete_vector_store_response import DeleteVectorStoreResponse
    from .delete_vector_store_response_object import DeleteVectorStoreResponseObject
    from .done_event import DoneEvent
    from .done_event_data import DoneEventData
    from .done_event_event import DoneEventEvent
    from .embedding import Embedding
    from .embedding_object import EmbeddingObject
    from .error import Error
    from .error_event import ErrorEvent
    from .error_event_event import ErrorEventEvent
    from .error_response import ErrorResponse
    from .file_search_ranking_options import FileSearchRankingOptions
    from .file_search_ranking_options_ranker import FileSearchRankingOptionsRanker
    from .fine_tune_chat_completion_request_assistant_message import FineTuneChatCompletionRequestAssistantMessage
    from .fine_tune_chat_request_input import FineTuneChatRequestInput
    from .fine_tune_chat_request_input_messages_item import FineTuneChatRequestInputMessagesItem
    from .fine_tune_completion_request_input import FineTuneCompletionRequestInput
    from .fine_tune_dpo_method import FineTuneDpoMethod
    from .fine_tune_dpo_method_hyperparameters import FineTuneDpoMethodHyperparameters
    from .fine_tune_dpo_method_hyperparameters_batch_size import FineTuneDpoMethodHyperparametersBatchSize
    from .fine_tune_dpo_method_hyperparameters_batch_size_zero import FineTuneDpoMethodHyperparametersBatchSizeZero
    from .fine_tune_dpo_method_hyperparameters_beta import FineTuneDpoMethodHyperparametersBeta
    from .fine_tune_dpo_method_hyperparameters_beta_zero import FineTuneDpoMethodHyperparametersBetaZero
    from .fine_tune_dpo_method_hyperparameters_learning_rate_multiplier import (
        FineTuneDpoMethodHyperparametersLearningRateMultiplier,
    )
    from .fine_tune_dpo_method_hyperparameters_learning_rate_multiplier_zero import (
        FineTuneDpoMethodHyperparametersLearningRateMultiplierZero,
    )
    from .fine_tune_dpo_method_hyperparameters_n_epochs import FineTuneDpoMethodHyperparametersNEpochs
    from .fine_tune_dpo_method_hyperparameters_n_epochs_zero import FineTuneDpoMethodHyperparametersNEpochsZero
    from .fine_tune_method import FineTuneMethod
    from .fine_tune_method_type import FineTuneMethodType
    from .fine_tune_preference_request_input import FineTunePreferenceRequestInput
    from .fine_tune_preference_request_input_input import FineTunePreferenceRequestInputInput
    from .fine_tune_preference_request_input_input_messages_item import FineTunePreferenceRequestInputInputMessagesItem
    from .fine_tune_supervised_method import FineTuneSupervisedMethod
    from .fine_tune_supervised_method_hyperparameters import FineTuneSupervisedMethodHyperparameters
    from .fine_tune_supervised_method_hyperparameters_batch_size import FineTuneSupervisedMethodHyperparametersBatchSize
    from .fine_tune_supervised_method_hyperparameters_batch_size_zero import (
        FineTuneSupervisedMethodHyperparametersBatchSizeZero,
    )
    from .fine_tune_supervised_method_hyperparameters_learning_rate_multiplier import (
        FineTuneSupervisedMethodHyperparametersLearningRateMultiplier,
    )
    from .fine_tune_supervised_method_hyperparameters_learning_rate_multiplier_zero import (
        FineTuneSupervisedMethodHyperparametersLearningRateMultiplierZero,
    )
    from .fine_tune_supervised_method_hyperparameters_n_epochs import FineTuneSupervisedMethodHyperparametersNEpochs
    from .fine_tune_supervised_method_hyperparameters_n_epochs_zero import (
        FineTuneSupervisedMethodHyperparametersNEpochsZero,
    )
    from .fine_tuning_integration import FineTuningIntegration
    from .fine_tuning_integration_type import FineTuningIntegrationType
    from .fine_tuning_integration_wandb import FineTuningIntegrationWandb
    from .fine_tuning_job import FineTuningJob
    from .fine_tuning_job_checkpoint import FineTuningJobCheckpoint
    from .fine_tuning_job_checkpoint_metrics import FineTuningJobCheckpointMetrics
    from .fine_tuning_job_checkpoint_object import FineTuningJobCheckpointObject
    from .fine_tuning_job_error import FineTuningJobError
    from .fine_tuning_job_event import FineTuningJobEvent
    from .fine_tuning_job_event_level import FineTuningJobEventLevel
    from .fine_tuning_job_event_object import FineTuningJobEventObject
    from .fine_tuning_job_event_type import FineTuningJobEventType
    from .fine_tuning_job_hyperparameters import FineTuningJobHyperparameters
    from .fine_tuning_job_hyperparameters_batch_size import FineTuningJobHyperparametersBatchSize
    from .fine_tuning_job_hyperparameters_batch_size_zero import FineTuningJobHyperparametersBatchSizeZero
    from .fine_tuning_job_hyperparameters_learning_rate_multiplier import (
        FineTuningJobHyperparametersLearningRateMultiplier,
    )
    from .fine_tuning_job_hyperparameters_learning_rate_multiplier_zero import (
        FineTuningJobHyperparametersLearningRateMultiplierZero,
    )
    from .fine_tuning_job_hyperparameters_n_epochs import FineTuningJobHyperparametersNEpochs
    from .fine_tuning_job_hyperparameters_n_epochs_zero import FineTuningJobHyperparametersNEpochsZero
    from .fine_tuning_job_object import FineTuningJobObject
    from .fine_tuning_job_status import FineTuningJobStatus
    from .function_object import FunctionObject
    from .function_parameters import FunctionParameters
    from .image import Image
    from .images_response import ImagesResponse
    from .invite import Invite
    from .invite_delete_response import InviteDeleteResponse
    from .invite_delete_response_object import InviteDeleteResponseObject
    from .invite_list_response import InviteListResponse
    from .invite_list_response_object import InviteListResponseObject
    from .invite_object import InviteObject
    from .invite_projects_item import InviteProjectsItem
    from .invite_projects_item_role import InviteProjectsItemRole
    from .invite_role import InviteRole
    from .invite_status import InviteStatus
    from .list_assistants_response import ListAssistantsResponse
    from .list_audit_logs_request_effective_at import ListAuditLogsRequestEffectiveAt
    from .list_audit_logs_response import ListAuditLogsResponse
    from .list_audit_logs_response_object import ListAuditLogsResponseObject
    from .list_batches_response import ListBatchesResponse
    from .list_batches_response_object import ListBatchesResponseObject
    from .list_files_response import ListFilesResponse
    from .list_fine_tuning_job_checkpoints_response import ListFineTuningJobCheckpointsResponse
    from .list_fine_tuning_job_checkpoints_response_object import ListFineTuningJobCheckpointsResponseObject
    from .list_fine_tuning_job_events_response import ListFineTuningJobEventsResponse
    from .list_fine_tuning_job_events_response_object import ListFineTuningJobEventsResponseObject
    from .list_messages_response import ListMessagesResponse
    from .list_models_response import ListModelsResponse
    from .list_models_response_object import ListModelsResponseObject
    from .list_paginated_fine_tuning_jobs_response import ListPaginatedFineTuningJobsResponse
    from .list_paginated_fine_tuning_jobs_response_object import ListPaginatedFineTuningJobsResponseObject
    from .list_run_steps_response import ListRunStepsResponse
    from .list_runs_response import ListRunsResponse
    from .list_threads_response import ListThreadsResponse
    from .list_vector_store_files_response import ListVectorStoreFilesResponse
    from .list_vector_stores_response import ListVectorStoresResponse
    from .message_content_image_file_object import MessageContentImageFileObject
    from .message_content_image_file_object_image_file import MessageContentImageFileObjectImageFile
    from .message_content_image_file_object_image_file_detail import MessageContentImageFileObjectImageFileDetail
    from .message_content_image_url_object import MessageContentImageUrlObject
    from .message_content_image_url_object_image_url import MessageContentImageUrlObjectImageUrl
    from .message_content_image_url_object_image_url_detail import MessageContentImageUrlObjectImageUrlDetail
    from .message_content_refusal_object import MessageContentRefusalObject
    from .message_content_text_annotations_file_citation_object import MessageContentTextAnnotationsFileCitationObject
    from .message_content_text_annotations_file_citation_object_file_citation import (
        MessageContentTextAnnotationsFileCitationObjectFileCitation,
    )
    from .message_content_text_annotations_file_path_object import MessageContentTextAnnotationsFilePathObject
    from .message_content_text_annotations_file_path_object_file_path import (
        MessageContentTextAnnotationsFilePathObjectFilePath,
    )
    from .message_content_text_object import MessageContentTextObject
    from .message_content_text_object_text import MessageContentTextObjectText
    from .message_content_text_object_text_annotations_item import (
        MessageContentTextObjectTextAnnotationsItem,
        MessageContentTextObjectTextAnnotationsItem_FileCitation,
        MessageContentTextObjectTextAnnotationsItem_FilePath,
    )
    from .message_delta_content_image_file_object import MessageDeltaContentImageFileObject
    from .message_delta_content_image_file_object_image_file import MessageDeltaContentImageFileObjectImageFile
    from .message_delta_content_image_file_object_image_file_detail import (
        MessageDeltaContentImageFileObjectImageFileDetail,
    )
    from .message_delta_content_image_url_object import MessageDeltaContentImageUrlObject
    from .message_delta_content_image_url_object_image_url import MessageDeltaContentImageUrlObjectImageUrl
    from .message_delta_content_image_url_object_image_url_detail import MessageDeltaContentImageUrlObjectImageUrlDetail
    from .message_delta_content_refusal_object import MessageDeltaContentRefusalObject
    from .message_delta_content_text_annotations_file_citation_object import (
        MessageDeltaContentTextAnnotationsFileCitationObject,
    )
    from .message_delta_content_text_annotations_file_citation_object_file_citation import (
        MessageDeltaContentTextAnnotationsFileCitationObjectFileCitation,
    )
    from .message_delta_content_text_annotations_file_path_object import (
        MessageDeltaContentTextAnnotationsFilePathObject,
    )
    from .message_delta_content_text_annotations_file_path_object_file_path import (
        MessageDeltaContentTextAnnotationsFilePathObjectFilePath,
    )
    from .message_delta_content_text_object import MessageDeltaContentTextObject
    from .message_delta_content_text_object_text import MessageDeltaContentTextObjectText
    from .message_delta_content_text_object_text_annotations_item import (
        MessageDeltaContentTextObjectTextAnnotationsItem,
        MessageDeltaContentTextObjectTextAnnotationsItem_FileCitation,
        MessageDeltaContentTextObjectTextAnnotationsItem_FilePath,
    )
    from .message_delta_object import MessageDeltaObject
    from .message_delta_object_delta import MessageDeltaObjectDelta
    from .message_delta_object_delta_content_item import (
        MessageDeltaObjectDeltaContentItem,
        MessageDeltaObjectDeltaContentItem_ImageFile,
        MessageDeltaObjectDeltaContentItem_ImageUrl,
        MessageDeltaObjectDeltaContentItem_Refusal,
        MessageDeltaObjectDeltaContentItem_Text,
    )
    from .message_delta_object_delta_role import MessageDeltaObjectDeltaRole
    from .message_delta_object_object import MessageDeltaObjectObject
    from .message_object import MessageObject
    from .message_object_attachments_item import MessageObjectAttachmentsItem
    from .message_object_attachments_item_tools_item import (
        MessageObjectAttachmentsItemToolsItem,
        MessageObjectAttachmentsItemToolsItem_CodeInterpreter,
        MessageObjectAttachmentsItemToolsItem_FileSearch,
    )
    from .message_object_content_item import (
        MessageObjectContentItem,
        MessageObjectContentItem_ImageFile,
        MessageObjectContentItem_ImageUrl,
        MessageObjectContentItem_Refusal,
        MessageObjectContentItem_Text,
    )
    from .message_object_incomplete_details import MessageObjectIncompleteDetails
    from .message_object_incomplete_details_reason import MessageObjectIncompleteDetailsReason
    from .message_object_object import MessageObjectObject
    from .message_object_role import MessageObjectRole
    from .message_object_status import MessageObjectStatus
    from .message_request_content_text_object import MessageRequestContentTextObject
    from .message_stream_event import (
        MessageStreamEvent,
        MessageStreamEvent_ThreadMessageCompleted,
        MessageStreamEvent_ThreadMessageCreated,
        MessageStreamEvent_ThreadMessageDelta,
        MessageStreamEvent_ThreadMessageInProgress,
        MessageStreamEvent_ThreadMessageIncomplete,
    )
    from .message_stream_event_thread_message_completed import MessageStreamEventThreadMessageCompleted
    from .message_stream_event_thread_message_created import MessageStreamEventThreadMessageCreated
    from .message_stream_event_thread_message_delta import MessageStreamEventThreadMessageDelta
    from .message_stream_event_thread_message_in_progress import MessageStreamEventThreadMessageInProgress
    from .message_stream_event_thread_message_incomplete import MessageStreamEventThreadMessageIncomplete
    from .metadata import Metadata
    from .model import Model
    from .model_object import ModelObject
    from .open_ai_file import OpenAiFile
    from .open_ai_file_object import OpenAiFileObject
    from .open_ai_file_purpose import OpenAiFilePurpose
    from .other_chunking_strategy_response_param import OtherChunkingStrategyResponseParam
    from .parallel_tool_calls import ParallelToolCalls
    from .prediction_content import PredictionContent
    from .prediction_content_content import PredictionContentContent
    from .prediction_content_type import PredictionContentType
    from .project import Project
    from .project_api_key import ProjectApiKey
    from .project_api_key_delete_response import ProjectApiKeyDeleteResponse
    from .project_api_key_delete_response_object import ProjectApiKeyDeleteResponseObject
    from .project_api_key_list_response import ProjectApiKeyListResponse
    from .project_api_key_list_response_object import ProjectApiKeyListResponseObject
    from .project_api_key_object import ProjectApiKeyObject
    from .project_api_key_owner import ProjectApiKeyOwner
    from .project_api_key_owner_type import ProjectApiKeyOwnerType
    from .project_list_response import ProjectListResponse
    from .project_list_response_object import ProjectListResponseObject
    from .project_object import ProjectObject
    from .project_rate_limit import ProjectRateLimit
    from .project_rate_limit_list_response import ProjectRateLimitListResponse
    from .project_rate_limit_list_response_object import ProjectRateLimitListResponseObject
    from .project_rate_limit_object import ProjectRateLimitObject
    from .project_service_account import ProjectServiceAccount
    from .project_service_account_api_key import ProjectServiceAccountApiKey
    from .project_service_account_api_key_object import ProjectServiceAccountApiKeyObject
    from .project_service_account_create_response import ProjectServiceAccountCreateResponse
    from .project_service_account_create_response_object import ProjectServiceAccountCreateResponseObject
    from .project_service_account_create_response_role import ProjectServiceAccountCreateResponseRole
    from .project_service_account_delete_response import ProjectServiceAccountDeleteResponse
    from .project_service_account_delete_response_object import ProjectServiceAccountDeleteResponseObject
    from .project_service_account_list_response import ProjectServiceAccountListResponse
    from .project_service_account_list_response_object import ProjectServiceAccountListResponseObject
    from .project_service_account_object import ProjectServiceAccountObject
    from .project_service_account_role import ProjectServiceAccountRole
    from .project_status import ProjectStatus
    from .project_user import ProjectUser
    from .project_user_delete_response import ProjectUserDeleteResponse
    from .project_user_delete_response_object import ProjectUserDeleteResponseObject
    from .project_user_list_response import ProjectUserListResponse
    from .project_user_object import ProjectUserObject
    from .project_user_role import ProjectUserRole
    from .realtime_client_event_conversation_item_create import RealtimeClientEventConversationItemCreate
    from .realtime_client_event_conversation_item_create_type import RealtimeClientEventConversationItemCreateType
    from .realtime_client_event_conversation_item_delete import RealtimeClientEventConversationItemDelete
    from .realtime_client_event_conversation_item_delete_type import RealtimeClientEventConversationItemDeleteType
    from .realtime_client_event_conversation_item_truncate import RealtimeClientEventConversationItemTruncate
    from .realtime_client_event_conversation_item_truncate_type import RealtimeClientEventConversationItemTruncateType
    from .realtime_client_event_input_audio_buffer_append import RealtimeClientEventInputAudioBufferAppend
    from .realtime_client_event_input_audio_buffer_append_type import RealtimeClientEventInputAudioBufferAppendType
    from .realtime_client_event_input_audio_buffer_clear import RealtimeClientEventInputAudioBufferClear
    from .realtime_client_event_input_audio_buffer_clear_type import RealtimeClientEventInputAudioBufferClearType
    from .realtime_client_event_input_audio_buffer_commit import RealtimeClientEventInputAudioBufferCommit
    from .realtime_client_event_input_audio_buffer_commit_type import RealtimeClientEventInputAudioBufferCommitType
    from .realtime_client_event_response_cancel import RealtimeClientEventResponseCancel
    from .realtime_client_event_response_cancel_type import RealtimeClientEventResponseCancelType
    from .realtime_client_event_response_create import RealtimeClientEventResponseCreate
    from .realtime_client_event_response_create_type import RealtimeClientEventResponseCreateType
    from .realtime_client_event_session_update import RealtimeClientEventSessionUpdate
    from .realtime_client_event_session_update_type import RealtimeClientEventSessionUpdateType
    from .realtime_conversation_item import RealtimeConversationItem
    from .realtime_conversation_item_content_item import RealtimeConversationItemContentItem
    from .realtime_conversation_item_content_item_type import RealtimeConversationItemContentItemType
    from .realtime_conversation_item_object import RealtimeConversationItemObject
    from .realtime_conversation_item_role import RealtimeConversationItemRole
    from .realtime_conversation_item_status import RealtimeConversationItemStatus
    from .realtime_conversation_item_type import RealtimeConversationItemType
    from .realtime_conversation_item_with_reference import RealtimeConversationItemWithReference
    from .realtime_conversation_item_with_reference_content_item import RealtimeConversationItemWithReferenceContentItem
    from .realtime_conversation_item_with_reference_content_item_type import (
        RealtimeConversationItemWithReferenceContentItemType,
    )
    from .realtime_conversation_item_with_reference_object import RealtimeConversationItemWithReferenceObject
    from .realtime_conversation_item_with_reference_role import RealtimeConversationItemWithReferenceRole
    from .realtime_conversation_item_with_reference_status import RealtimeConversationItemWithReferenceStatus
    from .realtime_conversation_item_with_reference_type import RealtimeConversationItemWithReferenceType
    from .realtime_response import RealtimeResponse
    from .realtime_response_create_params import RealtimeResponseCreateParams
    from .realtime_response_create_params_conversation import RealtimeResponseCreateParamsConversation
    from .realtime_response_create_params_conversation_one import RealtimeResponseCreateParamsConversationOne
    from .realtime_response_create_params_max_response_output_tokens import (
        RealtimeResponseCreateParamsMaxResponseOutputTokens,
    )
    from .realtime_response_create_params_max_response_output_tokens_one import (
        RealtimeResponseCreateParamsMaxResponseOutputTokensOne,
    )
    from .realtime_response_create_params_modalities_item import RealtimeResponseCreateParamsModalitiesItem
    from .realtime_response_create_params_output_audio_format import RealtimeResponseCreateParamsOutputAudioFormat
    from .realtime_response_create_params_tools_item import RealtimeResponseCreateParamsToolsItem
    from .realtime_response_create_params_tools_item_type import RealtimeResponseCreateParamsToolsItemType
    from .realtime_response_create_params_voice import RealtimeResponseCreateParamsVoice
    from .realtime_response_max_output_tokens import RealtimeResponseMaxOutputTokens
    from .realtime_response_max_output_tokens_one import RealtimeResponseMaxOutputTokensOne
    from .realtime_response_modalities_item import RealtimeResponseModalitiesItem
    from .realtime_response_object import RealtimeResponseObject
    from .realtime_response_output_audio_format import RealtimeResponseOutputAudioFormat
    from .realtime_response_status import RealtimeResponseStatus
    from .realtime_response_status_details import RealtimeResponseStatusDetails
    from .realtime_response_status_details_error import RealtimeResponseStatusDetailsError
    from .realtime_response_status_details_reason import RealtimeResponseStatusDetailsReason
    from .realtime_response_status_details_type import RealtimeResponseStatusDetailsType
    from .realtime_response_usage import RealtimeResponseUsage
    from .realtime_response_usage_input_token_details import RealtimeResponseUsageInputTokenDetails
    from .realtime_response_usage_output_token_details import RealtimeResponseUsageOutputTokenDetails
    from .realtime_response_voice import RealtimeResponseVoice
    from .realtime_server_event_conversation_created import RealtimeServerEventConversationCreated
    from .realtime_server_event_conversation_created_conversation import (
        RealtimeServerEventConversationCreatedConversation,
    )
    from .realtime_server_event_conversation_created_type import RealtimeServerEventConversationCreatedType
    from .realtime_server_event_conversation_item_created import RealtimeServerEventConversationItemCreated
    from .realtime_server_event_conversation_item_created_type import RealtimeServerEventConversationItemCreatedType
    from .realtime_server_event_conversation_item_deleted import RealtimeServerEventConversationItemDeleted
    from .realtime_server_event_conversation_item_deleted_type import RealtimeServerEventConversationItemDeletedType
    from .realtime_server_event_conversation_item_input_audio_transcription_completed import (
        RealtimeServerEventConversationItemInputAudioTranscriptionCompleted,
    )
    from .realtime_server_event_conversation_item_input_audio_transcription_completed_type import (
        RealtimeServerEventConversationItemInputAudioTranscriptionCompletedType,
    )
    from .realtime_server_event_conversation_item_input_audio_transcription_failed import (
        RealtimeServerEventConversationItemInputAudioTranscriptionFailed,
    )
    from .realtime_server_event_conversation_item_input_audio_transcription_failed_error import (
        RealtimeServerEventConversationItemInputAudioTranscriptionFailedError,
    )
    from .realtime_server_event_conversation_item_input_audio_transcription_failed_type import (
        RealtimeServerEventConversationItemInputAudioTranscriptionFailedType,
    )
    from .realtime_server_event_conversation_item_truncated import RealtimeServerEventConversationItemTruncated
    from .realtime_server_event_conversation_item_truncated_type import RealtimeServerEventConversationItemTruncatedType
    from .realtime_server_event_error import RealtimeServerEventError
    from .realtime_server_event_error_error import RealtimeServerEventErrorError
    from .realtime_server_event_error_type import RealtimeServerEventErrorType
    from .realtime_server_event_input_audio_buffer_cleared import RealtimeServerEventInputAudioBufferCleared
    from .realtime_server_event_input_audio_buffer_cleared_type import RealtimeServerEventInputAudioBufferClearedType
    from .realtime_server_event_input_audio_buffer_committed import RealtimeServerEventInputAudioBufferCommitted
    from .realtime_server_event_input_audio_buffer_committed_type import (
        RealtimeServerEventInputAudioBufferCommittedType,
    )
    from .realtime_server_event_input_audio_buffer_speech_started import (
        RealtimeServerEventInputAudioBufferSpeechStarted,
    )
    from .realtime_server_event_input_audio_buffer_speech_started_type import (
        RealtimeServerEventInputAudioBufferSpeechStartedType,
    )
    from .realtime_server_event_input_audio_buffer_speech_stopped import (
        RealtimeServerEventInputAudioBufferSpeechStopped,
    )
    from .realtime_server_event_input_audio_buffer_speech_stopped_type import (
        RealtimeServerEventInputAudioBufferSpeechStoppedType,
    )
    from .realtime_server_event_rate_limits_updated import RealtimeServerEventRateLimitsUpdated
    from .realtime_server_event_rate_limits_updated_rate_limits_item import (
        RealtimeServerEventRateLimitsUpdatedRateLimitsItem,
    )
    from .realtime_server_event_rate_limits_updated_rate_limits_item_name import (
        RealtimeServerEventRateLimitsUpdatedRateLimitsItemName,
    )
    from .realtime_server_event_rate_limits_updated_type import RealtimeServerEventRateLimitsUpdatedType
    from .realtime_server_event_response_audio_delta import RealtimeServerEventResponseAudioDelta
    from .realtime_server_event_response_audio_delta_type import RealtimeServerEventResponseAudioDeltaType
    from .realtime_server_event_response_audio_done import RealtimeServerEventResponseAudioDone
    from .realtime_server_event_response_audio_done_type import RealtimeServerEventResponseAudioDoneType
    from .realtime_server_event_response_audio_transcript_delta import RealtimeServerEventResponseAudioTranscriptDelta
    from .realtime_server_event_response_audio_transcript_delta_type import (
        RealtimeServerEventResponseAudioTranscriptDeltaType,
    )
    from .realtime_server_event_response_audio_transcript_done import RealtimeServerEventResponseAudioTranscriptDone
    from .realtime_server_event_response_audio_transcript_done_type import (
        RealtimeServerEventResponseAudioTranscriptDoneType,
    )
    from .realtime_server_event_response_content_part_added import RealtimeServerEventResponseContentPartAdded
    from .realtime_server_event_response_content_part_added_part import RealtimeServerEventResponseContentPartAddedPart
    from .realtime_server_event_response_content_part_added_part_type import (
        RealtimeServerEventResponseContentPartAddedPartType,
    )
    from .realtime_server_event_response_content_part_added_type import RealtimeServerEventResponseContentPartAddedType
    from .realtime_server_event_response_content_part_done import RealtimeServerEventResponseContentPartDone
    from .realtime_server_event_response_content_part_done_part import RealtimeServerEventResponseContentPartDonePart
    from .realtime_server_event_response_content_part_done_part_type import (
        RealtimeServerEventResponseContentPartDonePartType,
    )
    from .realtime_server_event_response_content_part_done_type import RealtimeServerEventResponseContentPartDoneType
    from .realtime_server_event_response_created import RealtimeServerEventResponseCreated
    from .realtime_server_event_response_created_type import RealtimeServerEventResponseCreatedType
    from .realtime_server_event_response_done import RealtimeServerEventResponseDone
    from .realtime_server_event_response_done_type import RealtimeServerEventResponseDoneType
    from .realtime_server_event_response_function_call_arguments_delta import (
        RealtimeServerEventResponseFunctionCallArgumentsDelta,
    )
    from .realtime_server_event_response_function_call_arguments_delta_type import (
        RealtimeServerEventResponseFunctionCallArgumentsDeltaType,
    )
    from .realtime_server_event_response_function_call_arguments_done import (
        RealtimeServerEventResponseFunctionCallArgumentsDone,
    )
    from .realtime_server_event_response_function_call_arguments_done_type import (
        RealtimeServerEventResponseFunctionCallArgumentsDoneType,
    )
    from .realtime_server_event_response_output_item_added import RealtimeServerEventResponseOutputItemAdded
    from .realtime_server_event_response_output_item_added_type import RealtimeServerEventResponseOutputItemAddedType
    from .realtime_server_event_response_output_item_done import RealtimeServerEventResponseOutputItemDone
    from .realtime_server_event_response_output_item_done_type import RealtimeServerEventResponseOutputItemDoneType
    from .realtime_server_event_response_text_delta import RealtimeServerEventResponseTextDelta
    from .realtime_server_event_response_text_delta_type import RealtimeServerEventResponseTextDeltaType
    from .realtime_server_event_response_text_done import RealtimeServerEventResponseTextDone
    from .realtime_server_event_response_text_done_type import RealtimeServerEventResponseTextDoneType
    from .realtime_server_event_session_created import RealtimeServerEventSessionCreated
    from .realtime_server_event_session_created_type import RealtimeServerEventSessionCreatedType
    from .realtime_server_event_session_updated import RealtimeServerEventSessionUpdated
    from .realtime_server_event_session_updated_type import RealtimeServerEventSessionUpdatedType
    from .realtime_session import RealtimeSession
    from .realtime_session_create_request import RealtimeSessionCreateRequest
    from .realtime_session_create_request_input_audio_format import RealtimeSessionCreateRequestInputAudioFormat
    from .realtime_session_create_request_input_audio_transcription import (
        RealtimeSessionCreateRequestInputAudioTranscription,
    )
    from .realtime_session_create_request_max_response_output_tokens import (
        RealtimeSessionCreateRequestMaxResponseOutputTokens,
    )
    from .realtime_session_create_request_max_response_output_tokens_one import (
        RealtimeSessionCreateRequestMaxResponseOutputTokensOne,
    )
    from .realtime_session_create_request_model import RealtimeSessionCreateRequestModel
    from .realtime_session_create_request_output_audio_format import RealtimeSessionCreateRequestOutputAudioFormat
    from .realtime_session_create_request_tools_item import RealtimeSessionCreateRequestToolsItem
    from .realtime_session_create_request_tools_item_type import RealtimeSessionCreateRequestToolsItemType
    from .realtime_session_create_request_turn_detection import RealtimeSessionCreateRequestTurnDetection
    from .realtime_session_create_request_voice import RealtimeSessionCreateRequestVoice
    from .realtime_session_create_response import RealtimeSessionCreateResponse
    from .realtime_session_create_response_client_secret import RealtimeSessionCreateResponseClientSecret
    from .realtime_session_create_response_input_audio_transcription import (
        RealtimeSessionCreateResponseInputAudioTranscription,
    )
    from .realtime_session_create_response_max_response_output_tokens import (
        RealtimeSessionCreateResponseMaxResponseOutputTokens,
    )
    from .realtime_session_create_response_max_response_output_tokens_one import (
        RealtimeSessionCreateResponseMaxResponseOutputTokensOne,
    )
    from .realtime_session_create_response_tools_item import RealtimeSessionCreateResponseToolsItem
    from .realtime_session_create_response_tools_item_type import RealtimeSessionCreateResponseToolsItemType
    from .realtime_session_create_response_turn_detection import RealtimeSessionCreateResponseTurnDetection
    from .realtime_session_create_response_voice import RealtimeSessionCreateResponseVoice
    from .realtime_session_input_audio_format import RealtimeSessionInputAudioFormat
    from .realtime_session_input_audio_transcription import RealtimeSessionInputAudioTranscription
    from .realtime_session_max_response_output_tokens import RealtimeSessionMaxResponseOutputTokens
    from .realtime_session_max_response_output_tokens_one import RealtimeSessionMaxResponseOutputTokensOne
    from .realtime_session_model import RealtimeSessionModel
    from .realtime_session_model_one import RealtimeSessionModelOne
    from .realtime_session_output_audio_format import RealtimeSessionOutputAudioFormat
    from .realtime_session_tools_item import RealtimeSessionToolsItem
    from .realtime_session_tools_item_type import RealtimeSessionToolsItemType
    from .realtime_session_turn_detection import RealtimeSessionTurnDetection
    from .realtime_session_turn_detection_type import RealtimeSessionTurnDetectionType
    from .realtime_session_voice import RealtimeSessionVoice
    from .reasoning_effort import ReasoningEffort
    from .response_format_json_object import ResponseFormatJsonObject
    from .response_format_json_object_type import ResponseFormatJsonObjectType
    from .response_format_json_schema import ResponseFormatJsonSchema
    from .response_format_json_schema_json_schema import ResponseFormatJsonSchemaJsonSchema
    from .response_format_json_schema_schema import ResponseFormatJsonSchemaSchema
    from .response_format_json_schema_type import ResponseFormatJsonSchemaType
    from .response_format_text import ResponseFormatText
    from .response_format_text_type import ResponseFormatTextType
    from .run_completion_usage import RunCompletionUsage
    from .run_object import RunObject
    from .run_object_incomplete_details import RunObjectIncompleteDetails
    from .run_object_incomplete_details_reason import RunObjectIncompleteDetailsReason
    from .run_object_last_error import RunObjectLastError
    from .run_object_last_error_code import RunObjectLastErrorCode
    from .run_object_object import RunObjectObject
    from .run_object_required_action import RunObjectRequiredAction
    from .run_object_required_action_submit_tool_outputs import RunObjectRequiredActionSubmitToolOutputs
    from .run_object_required_action_type import RunObjectRequiredActionType
    from .run_object_response_format import RunObjectResponseFormat
    from .run_object_response_format_zero import RunObjectResponseFormatZero
    from .run_object_status import RunObjectStatus
    from .run_object_tool_choice import RunObjectToolChoice
    from .run_object_tool_choice_zero import RunObjectToolChoiceZero
    from .run_object_tools_item import (
        RunObjectToolsItem,
        RunObjectToolsItem_CodeInterpreter,
        RunObjectToolsItem_FileSearch,
        RunObjectToolsItem_Function,
    )
    from .run_object_truncation_strategy import RunObjectTruncationStrategy
    from .run_object_truncation_strategy_type import RunObjectTruncationStrategyType
    from .run_step_completion_usage import RunStepCompletionUsage
    from .run_step_delta_object import RunStepDeltaObject
    from .run_step_delta_object_delta import RunStepDeltaObjectDelta
    from .run_step_delta_object_delta_step_details import (
        RunStepDeltaObjectDeltaStepDetails,
        RunStepDeltaObjectDeltaStepDetails_MessageCreation,
        RunStepDeltaObjectDeltaStepDetails_ToolCalls,
    )
    from .run_step_delta_object_object import RunStepDeltaObjectObject
    from .run_step_delta_step_details_message_creation_object import RunStepDeltaStepDetailsMessageCreationObject
    from .run_step_delta_step_details_message_creation_object_message_creation import (
        RunStepDeltaStepDetailsMessageCreationObjectMessageCreation,
    )
    from .run_step_delta_step_details_tool_calls_code_object import RunStepDeltaStepDetailsToolCallsCodeObject
    from .run_step_delta_step_details_tool_calls_code_object_code_interpreter import (
        RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreter,
    )
    from .run_step_delta_step_details_tool_calls_code_object_code_interpreter_outputs_item import (
        RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem,
        RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Image,
        RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Logs,
    )
    from .run_step_delta_step_details_tool_calls_code_output_image_object import (
        RunStepDeltaStepDetailsToolCallsCodeOutputImageObject,
    )
    from .run_step_delta_step_details_tool_calls_code_output_image_object_image import (
        RunStepDeltaStepDetailsToolCallsCodeOutputImageObjectImage,
    )
    from .run_step_delta_step_details_tool_calls_code_output_logs_object import (
        RunStepDeltaStepDetailsToolCallsCodeOutputLogsObject,
    )
    from .run_step_delta_step_details_tool_calls_file_search_object import (
        RunStepDeltaStepDetailsToolCallsFileSearchObject,
    )
    from .run_step_delta_step_details_tool_calls_function_object import RunStepDeltaStepDetailsToolCallsFunctionObject
    from .run_step_delta_step_details_tool_calls_function_object_function import (
        RunStepDeltaStepDetailsToolCallsFunctionObjectFunction,
    )
    from .run_step_delta_step_details_tool_calls_object import RunStepDeltaStepDetailsToolCallsObject
    from .run_step_delta_step_details_tool_calls_object_tool_calls_item import (
        RunStepDeltaStepDetailsToolCallsObjectToolCallsItem,
        RunStepDeltaStepDetailsToolCallsObjectToolCallsItem_CodeInterpreter,
        RunStepDeltaStepDetailsToolCallsObjectToolCallsItem_FileSearch,
        RunStepDeltaStepDetailsToolCallsObjectToolCallsItem_Function,
    )
    from .run_step_details_message_creation_object import RunStepDetailsMessageCreationObject
    from .run_step_details_message_creation_object_message_creation import (
        RunStepDetailsMessageCreationObjectMessageCreation,
    )
    from .run_step_details_tool_calls_code_object import RunStepDetailsToolCallsCodeObject
    from .run_step_details_tool_calls_code_object_code_interpreter import (
        RunStepDetailsToolCallsCodeObjectCodeInterpreter,
    )
    from .run_step_details_tool_calls_code_object_code_interpreter_outputs_item import (
        RunStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem,
        RunStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Image,
        RunStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Logs,
    )
    from .run_step_details_tool_calls_code_output_image_object import RunStepDetailsToolCallsCodeOutputImageObject
    from .run_step_details_tool_calls_code_output_image_object_image import (
        RunStepDetailsToolCallsCodeOutputImageObjectImage,
    )
    from .run_step_details_tool_calls_code_output_logs_object import RunStepDetailsToolCallsCodeOutputLogsObject
    from .run_step_details_tool_calls_file_search_object import RunStepDetailsToolCallsFileSearchObject
    from .run_step_details_tool_calls_file_search_object_file_search import (
        RunStepDetailsToolCallsFileSearchObjectFileSearch,
    )
    from .run_step_details_tool_calls_file_search_ranking_options_object import (
        RunStepDetailsToolCallsFileSearchRankingOptionsObject,
    )
    from .run_step_details_tool_calls_file_search_ranking_options_object_ranker import (
        RunStepDetailsToolCallsFileSearchRankingOptionsObjectRanker,
    )
    from .run_step_details_tool_calls_file_search_result_object import RunStepDetailsToolCallsFileSearchResultObject
    from .run_step_details_tool_calls_file_search_result_object_content_item import (
        RunStepDetailsToolCallsFileSearchResultObjectContentItem,
    )
    from .run_step_details_tool_calls_file_search_result_object_content_item_type import (
        RunStepDetailsToolCallsFileSearchResultObjectContentItemType,
    )
    from .run_step_details_tool_calls_function_object import RunStepDetailsToolCallsFunctionObject
    from .run_step_details_tool_calls_function_object_function import RunStepDetailsToolCallsFunctionObjectFunction
    from .run_step_details_tool_calls_object import RunStepDetailsToolCallsObject
    from .run_step_details_tool_calls_object_tool_calls_item import (
        RunStepDetailsToolCallsObjectToolCallsItem,
        RunStepDetailsToolCallsObjectToolCallsItem_CodeInterpreter,
        RunStepDetailsToolCallsObjectToolCallsItem_FileSearch,
        RunStepDetailsToolCallsObjectToolCallsItem_Function,
    )
    from .run_step_object import RunStepObject
    from .run_step_object_last_error import RunStepObjectLastError
    from .run_step_object_last_error_code import RunStepObjectLastErrorCode
    from .run_step_object_object import RunStepObjectObject
    from .run_step_object_status import RunStepObjectStatus
    from .run_step_object_step_details import (
        RunStepObjectStepDetails,
        RunStepObjectStepDetails_MessageCreation,
        RunStepObjectStepDetails_ToolCalls,
    )
    from .run_step_object_type import RunStepObjectType
    from .run_step_stream_event import (
        RunStepStreamEvent,
        RunStepStreamEvent_ThreadRunStepCancelled,
        RunStepStreamEvent_ThreadRunStepCompleted,
        RunStepStreamEvent_ThreadRunStepCreated,
        RunStepStreamEvent_ThreadRunStepDelta,
        RunStepStreamEvent_ThreadRunStepExpired,
        RunStepStreamEvent_ThreadRunStepFailed,
        RunStepStreamEvent_ThreadRunStepInProgress,
    )
    from .run_step_stream_event_thread_run_step_cancelled import RunStepStreamEventThreadRunStepCancelled
    from .run_step_stream_event_thread_run_step_completed import RunStepStreamEventThreadRunStepCompleted
    from .run_step_stream_event_thread_run_step_created import RunStepStreamEventThreadRunStepCreated
    from .run_step_stream_event_thread_run_step_delta import RunStepStreamEventThreadRunStepDelta
    from .run_step_stream_event_thread_run_step_expired import RunStepStreamEventThreadRunStepExpired
    from .run_step_stream_event_thread_run_step_failed import RunStepStreamEventThreadRunStepFailed
    from .run_step_stream_event_thread_run_step_in_progress import RunStepStreamEventThreadRunStepInProgress
    from .run_stream_event import (
        RunStreamEvent,
        RunStreamEvent_ThreadRunCancelled,
        RunStreamEvent_ThreadRunCancelling,
        RunStreamEvent_ThreadRunCompleted,
        RunStreamEvent_ThreadRunCreated,
        RunStreamEvent_ThreadRunExpired,
        RunStreamEvent_ThreadRunFailed,
        RunStreamEvent_ThreadRunInProgress,
        RunStreamEvent_ThreadRunIncomplete,
        RunStreamEvent_ThreadRunQueued,
        RunStreamEvent_ThreadRunRequiresAction,
    )
    from .run_stream_event_thread_run_cancelled import RunStreamEventThreadRunCancelled
    from .run_stream_event_thread_run_cancelling import RunStreamEventThreadRunCancelling
    from .run_stream_event_thread_run_completed import RunStreamEventThreadRunCompleted
    from .run_stream_event_thread_run_created import RunStreamEventThreadRunCreated
    from .run_stream_event_thread_run_expired import RunStreamEventThreadRunExpired
    from .run_stream_event_thread_run_failed import RunStreamEventThreadRunFailed
    from .run_stream_event_thread_run_in_progress import RunStreamEventThreadRunInProgress
    from .run_stream_event_thread_run_incomplete import RunStreamEventThreadRunIncomplete
    from .run_stream_event_thread_run_queued import RunStreamEventThreadRunQueued
    from .run_stream_event_thread_run_requires_action import RunStreamEventThreadRunRequiresAction
    from .run_tool_call_object import RunToolCallObject
    from .run_tool_call_object_function import RunToolCallObjectFunction
    from .run_tool_call_object_type import RunToolCallObjectType
    from .static_chunking_strategy import StaticChunkingStrategy
    from .static_chunking_strategy_request_param import StaticChunkingStrategyRequestParam
    from .static_chunking_strategy_response_param import StaticChunkingStrategyResponseParam
    from .thread_object import ThreadObject
    from .thread_object_object import ThreadObjectObject
    from .thread_object_tool_resources import ThreadObjectToolResources
    from .thread_object_tool_resources_code_interpreter import ThreadObjectToolResourcesCodeInterpreter
    from .thread_object_tool_resources_file_search import ThreadObjectToolResourcesFileSearch
    from .thread_stream_event import ThreadStreamEvent
    from .thread_stream_event_event import ThreadStreamEventEvent
    from .transcription_segment import TranscriptionSegment
    from .transcription_word import TranscriptionWord
    from .truncation_object import TruncationObject
    from .truncation_object_type import TruncationObjectType
    from .upload import Upload
    from .upload_file import UploadFile
    from .upload_file_object import UploadFileObject
    from .upload_file_purpose import UploadFilePurpose
    from .upload_object import UploadObject
    from .upload_part import UploadPart
    from .upload_part_object import UploadPartObject
    from .upload_status import UploadStatus
    from .usage_audio_speeches_result import UsageAudioSpeechesResult
    from .usage_audio_transcriptions_result import UsageAudioTranscriptionsResult
    from .usage_code_interpreter_sessions_result import UsageCodeInterpreterSessionsResult
    from .usage_completions_result import UsageCompletionsResult
    from .usage_embeddings_result import UsageEmbeddingsResult
    from .usage_images_result import UsageImagesResult
    from .usage_moderations_result import UsageModerationsResult
    from .usage_response import UsageResponse
    from .usage_response_object import UsageResponseObject
    from .usage_time_bucket import UsageTimeBucket
    from .usage_time_bucket_object import UsageTimeBucketObject
    from .usage_time_bucket_result_item import (
        UsageTimeBucketResultItem,
        UsageTimeBucketResultItem_OrganizationCostsResult,
        UsageTimeBucketResultItem_OrganizationUsageAudioSpeechesResult,
        UsageTimeBucketResultItem_OrganizationUsageAudioTranscriptionsResult,
        UsageTimeBucketResultItem_OrganizationUsageCodeInterpreterSessionsResult,
        UsageTimeBucketResultItem_OrganizationUsageCompletionsResult,
        UsageTimeBucketResultItem_OrganizationUsageEmbeddingsResult,
        UsageTimeBucketResultItem_OrganizationUsageImagesResult,
        UsageTimeBucketResultItem_OrganizationUsageModerationsResult,
        UsageTimeBucketResultItem_OrganizationUsageVectorStoresResult,
    )
    from .usage_vector_stores_result import UsageVectorStoresResult
    from .user import User
    from .user_delete_response import UserDeleteResponse
    from .user_delete_response_object import UserDeleteResponseObject
    from .user_list_response import UserListResponse
    from .user_list_response_object import UserListResponseObject
    from .user_object import UserObject
    from .user_role import UserRole
    from .vector_store_expiration_after import VectorStoreExpirationAfter
    from .vector_store_expiration_after_anchor import VectorStoreExpirationAfterAnchor
    from .vector_store_file_batch_object import VectorStoreFileBatchObject
    from .vector_store_file_batch_object_file_counts import VectorStoreFileBatchObjectFileCounts
    from .vector_store_file_batch_object_object import VectorStoreFileBatchObjectObject
    from .vector_store_file_batch_object_status import VectorStoreFileBatchObjectStatus
    from .vector_store_file_object import VectorStoreFileObject
    from .vector_store_file_object_chunking_strategy import (
        VectorStoreFileObjectChunkingStrategy,
        VectorStoreFileObjectChunkingStrategy_Other,
        VectorStoreFileObjectChunkingStrategy_Static,
    )
    from .vector_store_file_object_last_error import VectorStoreFileObjectLastError
    from .vector_store_file_object_last_error_code import VectorStoreFileObjectLastErrorCode
    from .vector_store_file_object_object import VectorStoreFileObjectObject
    from .vector_store_file_object_status import VectorStoreFileObjectStatus
    from .vector_store_object import VectorStoreObject
    from .vector_store_object_file_counts import VectorStoreObjectFileCounts
    from .vector_store_object_object import VectorStoreObjectObject
    from .vector_store_object_status import VectorStoreObjectStatus
_dynamic_imports: typing.Dict[str, str] = {
    "AdminApiKey": ".admin_api_key",
    "AdminApiKeyOwner": ".admin_api_key_owner",
    "AdminApiKeysDeleteResponse": ".admin_api_keys_delete_response",
    "AdminApiKeysListRequestOrder": ".admin_api_keys_list_request_order",
    "ApiKeyList": ".api_key_list",
    "AssistantObject": ".assistant_object",
    "AssistantObjectObject": ".assistant_object_object",
    "AssistantObjectResponseFormat": ".assistant_object_response_format",
    "AssistantObjectResponseFormatZero": ".assistant_object_response_format_zero",
    "AssistantObjectToolResources": ".assistant_object_tool_resources",
    "AssistantObjectToolResourcesCodeInterpreter": ".assistant_object_tool_resources_code_interpreter",
    "AssistantObjectToolResourcesFileSearch": ".assistant_object_tool_resources_file_search",
    "AssistantObjectToolsItem": ".assistant_object_tools_item",
    "AssistantObjectToolsItem_CodeInterpreter": ".assistant_object_tools_item",
    "AssistantObjectToolsItem_FileSearch": ".assistant_object_tools_item",
    "AssistantObjectToolsItem_Function": ".assistant_object_tools_item",
    "AssistantStreamEvent": ".assistant_stream_event",
    "AssistantSupportedModels": ".assistant_supported_models",
    "AssistantToolsCode": ".assistant_tools_code",
    "AssistantToolsFileSearch": ".assistant_tools_file_search",
    "AssistantToolsFileSearchFileSearch": ".assistant_tools_file_search_file_search",
    "AssistantToolsFileSearchTypeOnly": ".assistant_tools_file_search_type_only",
    "AssistantToolsFunction": ".assistant_tools_function",
    "AssistantsApiResponseFormatOption": ".assistants_api_response_format_option",
    "AssistantsApiResponseFormatOptionZero": ".assistants_api_response_format_option_zero",
    "AssistantsApiToolChoiceOption": ".assistants_api_tool_choice_option",
    "AssistantsApiToolChoiceOptionZero": ".assistants_api_tool_choice_option_zero",
    "AssistantsNamedToolChoice": ".assistants_named_tool_choice",
    "AssistantsNamedToolChoiceFunction": ".assistants_named_tool_choice_function",
    "AssistantsNamedToolChoiceType": ".assistants_named_tool_choice_type",
    "AudioResponseFormat": ".audio_response_format",
    "AuditLog": ".audit_log",
    "AuditLogActor": ".audit_log_actor",
    "AuditLogActorApiKey": ".audit_log_actor_api_key",
    "AuditLogActorApiKeyType": ".audit_log_actor_api_key_type",
    "AuditLogActorServiceAccount": ".audit_log_actor_service_account",
    "AuditLogActorSession": ".audit_log_actor_session",
    "AuditLogActorType": ".audit_log_actor_type",
    "AuditLogActorUser": ".audit_log_actor_user",
    "AuditLogApiKeyCreated": ".audit_log_api_key_created",
    "AuditLogApiKeyCreatedData": ".audit_log_api_key_created_data",
    "AuditLogApiKeyDeleted": ".audit_log_api_key_deleted",
    "AuditLogApiKeyUpdated": ".audit_log_api_key_updated",
    "AuditLogApiKeyUpdatedChangesRequested": ".audit_log_api_key_updated_changes_requested",
    "AuditLogEventType": ".audit_log_event_type",
    "AuditLogInviteAccepted": ".audit_log_invite_accepted",
    "AuditLogInviteDeleted": ".audit_log_invite_deleted",
    "AuditLogInviteSent": ".audit_log_invite_sent",
    "AuditLogInviteSentData": ".audit_log_invite_sent_data",
    "AuditLogLoginFailed": ".audit_log_login_failed",
    "AuditLogLogoutFailed": ".audit_log_logout_failed",
    "AuditLogOrganizationUpdated": ".audit_log_organization_updated",
    "AuditLogOrganizationUpdatedChangesRequested": ".audit_log_organization_updated_changes_requested",
    "AuditLogOrganizationUpdatedChangesRequestedSettings": ".audit_log_organization_updated_changes_requested_settings",
    "AuditLogProject": ".audit_log_project",
    "AuditLogProjectArchived": ".audit_log_project_archived",
    "AuditLogProjectCreated": ".audit_log_project_created",
    "AuditLogProjectCreatedData": ".audit_log_project_created_data",
    "AuditLogProjectUpdated": ".audit_log_project_updated",
    "AuditLogProjectUpdatedChangesRequested": ".audit_log_project_updated_changes_requested",
    "AuditLogRateLimitDeleted": ".audit_log_rate_limit_deleted",
    "AuditLogRateLimitUpdated": ".audit_log_rate_limit_updated",
    "AuditLogRateLimitUpdatedChangesRequested": ".audit_log_rate_limit_updated_changes_requested",
    "AuditLogServiceAccountCreated": ".audit_log_service_account_created",
    "AuditLogServiceAccountCreatedData": ".audit_log_service_account_created_data",
    "AuditLogServiceAccountDeleted": ".audit_log_service_account_deleted",
    "AuditLogServiceAccountUpdated": ".audit_log_service_account_updated",
    "AuditLogServiceAccountUpdatedChangesRequested": ".audit_log_service_account_updated_changes_requested",
    "AuditLogUserAdded": ".audit_log_user_added",
    "AuditLogUserAddedData": ".audit_log_user_added_data",
    "AuditLogUserDeleted": ".audit_log_user_deleted",
    "AuditLogUserUpdated": ".audit_log_user_updated",
    "AuditLogUserUpdatedChangesRequested": ".audit_log_user_updated_changes_requested",
    "AutoChunkingStrategyRequestParam": ".auto_chunking_strategy_request_param",
    "Batch": ".batch",
    "BatchErrors": ".batch_errors",
    "BatchErrorsDataItem": ".batch_errors_data_item",
    "BatchObject": ".batch_object",
    "BatchRequestCounts": ".batch_request_counts",
    "BatchRequestInput": ".batch_request_input",
    "BatchRequestInputMethod": ".batch_request_input_method",
    "BatchRequestOutput": ".batch_request_output",
    "BatchRequestOutputError": ".batch_request_output_error",
    "BatchRequestOutputResponse": ".batch_request_output_response",
    "BatchStatus": ".batch_status",
    "CancelUploadRequest": ".cancel_upload_request",
    "ChatCompletionFunctionCallOption": ".chat_completion_function_call_option",
    "ChatCompletionMessageToolCall": ".chat_completion_message_tool_call",
    "ChatCompletionMessageToolCallChunk": ".chat_completion_message_tool_call_chunk",
    "ChatCompletionMessageToolCallChunkFunction": ".chat_completion_message_tool_call_chunk_function",
    "ChatCompletionMessageToolCallChunkType": ".chat_completion_message_tool_call_chunk_type",
    "ChatCompletionMessageToolCallFunction": ".chat_completion_message_tool_call_function",
    "ChatCompletionMessageToolCallType": ".chat_completion_message_tool_call_type",
    "ChatCompletionMessageToolCalls": ".chat_completion_message_tool_calls",
    "ChatCompletionModalities": ".chat_completion_modalities",
    "ChatCompletionModalitiesItem": ".chat_completion_modalities_item",
    "ChatCompletionNamedToolChoice": ".chat_completion_named_tool_choice",
    "ChatCompletionNamedToolChoiceFunction": ".chat_completion_named_tool_choice_function",
    "ChatCompletionNamedToolChoiceType": ".chat_completion_named_tool_choice_type",
    "ChatCompletionRequestAssistantMessage": ".chat_completion_request_assistant_message",
    "ChatCompletionRequestAssistantMessageAudio": ".chat_completion_request_assistant_message_audio",
    "ChatCompletionRequestAssistantMessageContent": ".chat_completion_request_assistant_message_content",
    "ChatCompletionRequestAssistantMessageContentPart": ".chat_completion_request_assistant_message_content_part",
    "ChatCompletionRequestAssistantMessageContentPart_Refusal": ".chat_completion_request_assistant_message_content_part",
    "ChatCompletionRequestAssistantMessageContentPart_Text": ".chat_completion_request_assistant_message_content_part",
    "ChatCompletionRequestAssistantMessageRole": ".chat_completion_request_assistant_message_role",
    "ChatCompletionRequestDeveloperMessage": ".chat_completion_request_developer_message",
    "ChatCompletionRequestDeveloperMessageContent": ".chat_completion_request_developer_message_content",
    "ChatCompletionRequestMessage": ".chat_completion_request_message",
    "ChatCompletionRequestMessageContentPartAudio": ".chat_completion_request_message_content_part_audio",
    "ChatCompletionRequestMessageContentPartAudioInputAudio": ".chat_completion_request_message_content_part_audio_input_audio",
    "ChatCompletionRequestMessageContentPartAudioInputAudioFormat": ".chat_completion_request_message_content_part_audio_input_audio_format",
    "ChatCompletionRequestMessageContentPartImage": ".chat_completion_request_message_content_part_image",
    "ChatCompletionRequestMessageContentPartImageImageUrl": ".chat_completion_request_message_content_part_image_image_url",
    "ChatCompletionRequestMessageContentPartImageImageUrlDetail": ".chat_completion_request_message_content_part_image_image_url_detail",
    "ChatCompletionRequestMessageContentPartRefusal": ".chat_completion_request_message_content_part_refusal",
    "ChatCompletionRequestMessageContentPartText": ".chat_completion_request_message_content_part_text",
    "ChatCompletionRequestMessageContentPartTextType": ".chat_completion_request_message_content_part_text_type",
    "ChatCompletionRequestMessage_Assistant": ".chat_completion_request_message",
    "ChatCompletionRequestMessage_Developer": ".chat_completion_request_message",
    "ChatCompletionRequestMessage_System": ".chat_completion_request_message",
    "ChatCompletionRequestMessage_Tool": ".chat_completion_request_message",
    "ChatCompletionRequestMessage_User": ".chat_completion_request_message",
    "ChatCompletionRequestSystemMessage": ".chat_completion_request_system_message",
    "ChatCompletionRequestSystemMessageContent": ".chat_completion_request_system_message_content",
    "ChatCompletionRequestSystemMessageContentPart": ".chat_completion_request_system_message_content_part",
    "ChatCompletionRequestSystemMessageRole": ".chat_completion_request_system_message_role",
    "ChatCompletionRequestToolMessage": ".chat_completion_request_tool_message",
    "ChatCompletionRequestToolMessageContent": ".chat_completion_request_tool_message_content",
    "ChatCompletionRequestToolMessageContentPart": ".chat_completion_request_tool_message_content_part",
    "ChatCompletionRequestToolMessageRole": ".chat_completion_request_tool_message_role",
    "ChatCompletionRequestUserMessage": ".chat_completion_request_user_message",
    "ChatCompletionRequestUserMessageContent": ".chat_completion_request_user_message_content",
    "ChatCompletionRequestUserMessageContentPart": ".chat_completion_request_user_message_content_part",
    "ChatCompletionRequestUserMessageContentPart_ImageUrl": ".chat_completion_request_user_message_content_part",
    "ChatCompletionRequestUserMessageContentPart_InputAudio": ".chat_completion_request_user_message_content_part",
    "ChatCompletionRequestUserMessageContentPart_Text": ".chat_completion_request_user_message_content_part",
    "ChatCompletionRequestUserMessageRole": ".chat_completion_request_user_message_role",
    "ChatCompletionResponseMessage": ".chat_completion_response_message",
    "ChatCompletionResponseMessageAudio": ".chat_completion_response_message_audio",
    "ChatCompletionResponseMessageRole": ".chat_completion_response_message_role",
    "ChatCompletionRole": ".chat_completion_role",
    "ChatCompletionStreamOptions": ".chat_completion_stream_options",
    "ChatCompletionStreamResponseDelta": ".chat_completion_stream_response_delta",
    "ChatCompletionStreamResponseDeltaRole": ".chat_completion_stream_response_delta_role",
    "ChatCompletionTokenLogprob": ".chat_completion_token_logprob",
    "ChatCompletionTokenLogprobTopLogprobsItem": ".chat_completion_token_logprob_top_logprobs_item",
    "ChatCompletionTool": ".chat_completion_tool",
    "ChatCompletionToolChoiceOption": ".chat_completion_tool_choice_option",
    "ChatCompletionToolChoiceOptionZero": ".chat_completion_tool_choice_option_zero",
    "ChatCompletionToolType": ".chat_completion_tool_type",
    "ChunkingStrategyRequestParam": ".chunking_strategy_request_param",
    "ChunkingStrategyRequestParam_Auto": ".chunking_strategy_request_param",
    "ChunkingStrategyRequestParam_Static": ".chunking_strategy_request_param",
    "CompletionUsage": ".completion_usage",
    "CompletionUsageCompletionTokensDetails": ".completion_usage_completion_tokens_details",
    "CompletionUsagePromptTokensDetails": ".completion_usage_prompt_tokens_details",
    "CostsResult": ".costs_result",
    "CostsResultAmount": ".costs_result_amount",
    "CreateChatCompletionFunctionResponse": ".create_chat_completion_function_response",
    "CreateChatCompletionFunctionResponseChoicesItem": ".create_chat_completion_function_response_choices_item",
    "CreateChatCompletionFunctionResponseChoicesItemFinishReason": ".create_chat_completion_function_response_choices_item_finish_reason",
    "CreateChatCompletionFunctionResponseObject": ".create_chat_completion_function_response_object",
    "CreateChatCompletionImageResponse": ".create_chat_completion_image_response",
    "CreateChatCompletionResponse": ".create_chat_completion_response",
    "CreateChatCompletionResponseChoicesItem": ".create_chat_completion_response_choices_item",
    "CreateChatCompletionResponseChoicesItemFinishReason": ".create_chat_completion_response_choices_item_finish_reason",
    "CreateChatCompletionResponseChoicesItemLogprobs": ".create_chat_completion_response_choices_item_logprobs",
    "CreateChatCompletionResponseObject": ".create_chat_completion_response_object",
    "CreateChatCompletionResponseServiceTier": ".create_chat_completion_response_service_tier",
    "CreateChatCompletionStreamResponse": ".create_chat_completion_stream_response",
    "CreateChatCompletionStreamResponseChoicesItem": ".create_chat_completion_stream_response_choices_item",
    "CreateChatCompletionStreamResponseChoicesItemFinishReason": ".create_chat_completion_stream_response_choices_item_finish_reason",
    "CreateChatCompletionStreamResponseChoicesItemLogprobs": ".create_chat_completion_stream_response_choices_item_logprobs",
    "CreateChatCompletionStreamResponseObject": ".create_chat_completion_stream_response_object",
    "CreateChatCompletionStreamResponseServiceTier": ".create_chat_completion_stream_response_service_tier",
    "CreateChatCompletionStreamResponseUsage": ".create_chat_completion_stream_response_usage",
    "CreateCompletionResponse": ".create_completion_response",
    "CreateCompletionResponseChoicesItem": ".create_completion_response_choices_item",
    "CreateCompletionResponseChoicesItemFinishReason": ".create_completion_response_choices_item_finish_reason",
    "CreateCompletionResponseChoicesItemLogprobs": ".create_completion_response_choices_item_logprobs",
    "CreateCompletionResponseObject": ".create_completion_response_object",
    "CreateEmbeddingResponse": ".create_embedding_response",
    "CreateEmbeddingResponseObject": ".create_embedding_response_object",
    "CreateEmbeddingResponseUsage": ".create_embedding_response_usage",
    "CreateMessageRequest": ".create_message_request",
    "CreateMessageRequestAttachmentsItem": ".create_message_request_attachments_item",
    "CreateMessageRequestAttachmentsItemToolsItem": ".create_message_request_attachments_item_tools_item",
    "CreateMessageRequestAttachmentsItemToolsItem_CodeInterpreter": ".create_message_request_attachments_item_tools_item",
    "CreateMessageRequestAttachmentsItemToolsItem_FileSearch": ".create_message_request_attachments_item_tools_item",
    "CreateMessageRequestContent": ".create_message_request_content",
    "CreateMessageRequestContentOneItem": ".create_message_request_content_one_item",
    "CreateMessageRequestContentOneItem_ImageFile": ".create_message_request_content_one_item",
    "CreateMessageRequestContentOneItem_ImageUrl": ".create_message_request_content_one_item",
    "CreateMessageRequestContentOneItem_Text": ".create_message_request_content_one_item",
    "CreateMessageRequestRole": ".create_message_request_role",
    "CreateModerationResponse": ".create_moderation_response",
    "CreateModerationResponseResultsItem": ".create_moderation_response_results_item",
    "CreateModerationResponseResultsItemCategories": ".create_moderation_response_results_item_categories",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypes": ".create_moderation_response_results_item_category_applied_input_types",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesHarassmentItem": ".create_moderation_response_results_item_category_applied_input_types_harassment_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesHarassmentThreateningItem": ".create_moderation_response_results_item_category_applied_input_types_harassment_threatening_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesHateItem": ".create_moderation_response_results_item_category_applied_input_types_hate_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesHateThreateningItem": ".create_moderation_response_results_item_category_applied_input_types_hate_threatening_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesIllicitItem": ".create_moderation_response_results_item_category_applied_input_types_illicit_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesIllicitViolentItem": ".create_moderation_response_results_item_category_applied_input_types_illicit_violent_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmInstructionsItem": ".create_moderation_response_results_item_category_applied_input_types_self_harm_instructions_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmIntentItem": ".create_moderation_response_results_item_category_applied_input_types_self_harm_intent_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmItem": ".create_moderation_response_results_item_category_applied_input_types_self_harm_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualItem": ".create_moderation_response_results_item_category_applied_input_types_sexual_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualMinorsItem": ".create_moderation_response_results_item_category_applied_input_types_sexual_minors_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceGraphicItem": ".create_moderation_response_results_item_category_applied_input_types_violence_graphic_item",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceItem": ".create_moderation_response_results_item_category_applied_input_types_violence_item",
    "CreateModerationResponseResultsItemCategoryScores": ".create_moderation_response_results_item_category_scores",
    "CreateThreadRequest": ".create_thread_request",
    "CreateThreadRequestToolResources": ".create_thread_request_tool_resources",
    "CreateThreadRequestToolResourcesCodeInterpreter": ".create_thread_request_tool_resources_code_interpreter",
    "CreateThreadRequestToolResourcesFileSearch": ".create_thread_request_tool_resources_file_search",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItem": ".create_thread_request_tool_resources_file_search_vector_stores_item",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy": ".create_thread_request_tool_resources_file_search_vector_stores_item_chunking_strategy",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyAuto": ".create_thread_request_tool_resources_file_search_vector_stores_item_chunking_strategy_auto",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStatic": ".create_thread_request_tool_resources_file_search_vector_stores_item_chunking_strategy_static",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStaticStatic": ".create_thread_request_tool_resources_file_search_vector_stores_item_chunking_strategy_static_static",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Auto": ".create_thread_request_tool_resources_file_search_vector_stores_item_chunking_strategy",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Static": ".create_thread_request_tool_resources_file_search_vector_stores_item_chunking_strategy",
    "CreateTranscriptionResponseJson": ".create_transcription_response_json",
    "CreateTranscriptionResponseVerboseJson": ".create_transcription_response_verbose_json",
    "CreateTranslationResponseJson": ".create_translation_response_json",
    "CreateTranslationResponseVerboseJson": ".create_translation_response_verbose_json",
    "DefaultProjectErrorResponse": ".default_project_error_response",
    "DeleteAssistantResponse": ".delete_assistant_response",
    "DeleteAssistantResponseObject": ".delete_assistant_response_object",
    "DeleteFileResponse": ".delete_file_response",
    "DeleteFileResponseObject": ".delete_file_response_object",
    "DeleteMessageResponse": ".delete_message_response",
    "DeleteMessageResponseObject": ".delete_message_response_object",
    "DeleteModelResponse": ".delete_model_response",
    "DeleteThreadResponse": ".delete_thread_response",
    "DeleteThreadResponseObject": ".delete_thread_response_object",
    "DeleteVectorStoreFileResponse": ".delete_vector_store_file_response",
    "DeleteVectorStoreFileResponseObject": ".delete_vector_store_file_response_object",
    "DeleteVectorStoreResponse": ".delete_vector_store_response",
    "DeleteVectorStoreResponseObject": ".delete_vector_store_response_object",
    "DoneEvent": ".done_event",
    "DoneEventData": ".done_event_data",
    "DoneEventEvent": ".done_event_event",
    "Embedding": ".embedding",
    "EmbeddingObject": ".embedding_object",
    "Error": ".error",
    "ErrorEvent": ".error_event",
    "ErrorEventEvent": ".error_event_event",
    "ErrorResponse": ".error_response",
    "FileSearchRankingOptions": ".file_search_ranking_options",
    "FileSearchRankingOptionsRanker": ".file_search_ranking_options_ranker",
    "FineTuneChatCompletionRequestAssistantMessage": ".fine_tune_chat_completion_request_assistant_message",
    "FineTuneChatRequestInput": ".fine_tune_chat_request_input",
    "FineTuneChatRequestInputMessagesItem": ".fine_tune_chat_request_input_messages_item",
    "FineTuneCompletionRequestInput": ".fine_tune_completion_request_input",
    "FineTuneDpoMethod": ".fine_tune_dpo_method",
    "FineTuneDpoMethodHyperparameters": ".fine_tune_dpo_method_hyperparameters",
    "FineTuneDpoMethodHyperparametersBatchSize": ".fine_tune_dpo_method_hyperparameters_batch_size",
    "FineTuneDpoMethodHyperparametersBatchSizeZero": ".fine_tune_dpo_method_hyperparameters_batch_size_zero",
    "FineTuneDpoMethodHyperparametersBeta": ".fine_tune_dpo_method_hyperparameters_beta",
    "FineTuneDpoMethodHyperparametersBetaZero": ".fine_tune_dpo_method_hyperparameters_beta_zero",
    "FineTuneDpoMethodHyperparametersLearningRateMultiplier": ".fine_tune_dpo_method_hyperparameters_learning_rate_multiplier",
    "FineTuneDpoMethodHyperparametersLearningRateMultiplierZero": ".fine_tune_dpo_method_hyperparameters_learning_rate_multiplier_zero",
    "FineTuneDpoMethodHyperparametersNEpochs": ".fine_tune_dpo_method_hyperparameters_n_epochs",
    "FineTuneDpoMethodHyperparametersNEpochsZero": ".fine_tune_dpo_method_hyperparameters_n_epochs_zero",
    "FineTuneMethod": ".fine_tune_method",
    "FineTuneMethodType": ".fine_tune_method_type",
    "FineTunePreferenceRequestInput": ".fine_tune_preference_request_input",
    "FineTunePreferenceRequestInputInput": ".fine_tune_preference_request_input_input",
    "FineTunePreferenceRequestInputInputMessagesItem": ".fine_tune_preference_request_input_input_messages_item",
    "FineTuneSupervisedMethod": ".fine_tune_supervised_method",
    "FineTuneSupervisedMethodHyperparameters": ".fine_tune_supervised_method_hyperparameters",
    "FineTuneSupervisedMethodHyperparametersBatchSize": ".fine_tune_supervised_method_hyperparameters_batch_size",
    "FineTuneSupervisedMethodHyperparametersBatchSizeZero": ".fine_tune_supervised_method_hyperparameters_batch_size_zero",
    "FineTuneSupervisedMethodHyperparametersLearningRateMultiplier": ".fine_tune_supervised_method_hyperparameters_learning_rate_multiplier",
    "FineTuneSupervisedMethodHyperparametersLearningRateMultiplierZero": ".fine_tune_supervised_method_hyperparameters_learning_rate_multiplier_zero",
    "FineTuneSupervisedMethodHyperparametersNEpochs": ".fine_tune_supervised_method_hyperparameters_n_epochs",
    "FineTuneSupervisedMethodHyperparametersNEpochsZero": ".fine_tune_supervised_method_hyperparameters_n_epochs_zero",
    "FineTuningIntegration": ".fine_tuning_integration",
    "FineTuningIntegrationType": ".fine_tuning_integration_type",
    "FineTuningIntegrationWandb": ".fine_tuning_integration_wandb",
    "FineTuningJob": ".fine_tuning_job",
    "FineTuningJobCheckpoint": ".fine_tuning_job_checkpoint",
    "FineTuningJobCheckpointMetrics": ".fine_tuning_job_checkpoint_metrics",
    "FineTuningJobCheckpointObject": ".fine_tuning_job_checkpoint_object",
    "FineTuningJobError": ".fine_tuning_job_error",
    "FineTuningJobEvent": ".fine_tuning_job_event",
    "FineTuningJobEventLevel": ".fine_tuning_job_event_level",
    "FineTuningJobEventObject": ".fine_tuning_job_event_object",
    "FineTuningJobEventType": ".fine_tuning_job_event_type",
    "FineTuningJobHyperparameters": ".fine_tuning_job_hyperparameters",
    "FineTuningJobHyperparametersBatchSize": ".fine_tuning_job_hyperparameters_batch_size",
    "FineTuningJobHyperparametersBatchSizeZero": ".fine_tuning_job_hyperparameters_batch_size_zero",
    "FineTuningJobHyperparametersLearningRateMultiplier": ".fine_tuning_job_hyperparameters_learning_rate_multiplier",
    "FineTuningJobHyperparametersLearningRateMultiplierZero": ".fine_tuning_job_hyperparameters_learning_rate_multiplier_zero",
    "FineTuningJobHyperparametersNEpochs": ".fine_tuning_job_hyperparameters_n_epochs",
    "FineTuningJobHyperparametersNEpochsZero": ".fine_tuning_job_hyperparameters_n_epochs_zero",
    "FineTuningJobObject": ".fine_tuning_job_object",
    "FineTuningJobStatus": ".fine_tuning_job_status",
    "FunctionObject": ".function_object",
    "FunctionParameters": ".function_parameters",
    "Image": ".image",
    "ImagesResponse": ".images_response",
    "Invite": ".invite",
    "InviteDeleteResponse": ".invite_delete_response",
    "InviteDeleteResponseObject": ".invite_delete_response_object",
    "InviteListResponse": ".invite_list_response",
    "InviteListResponseObject": ".invite_list_response_object",
    "InviteObject": ".invite_object",
    "InviteProjectsItem": ".invite_projects_item",
    "InviteProjectsItemRole": ".invite_projects_item_role",
    "InviteRole": ".invite_role",
    "InviteStatus": ".invite_status",
    "ListAssistantsResponse": ".list_assistants_response",
    "ListAuditLogsRequestEffectiveAt": ".list_audit_logs_request_effective_at",
    "ListAuditLogsResponse": ".list_audit_logs_response",
    "ListAuditLogsResponseObject": ".list_audit_logs_response_object",
    "ListBatchesResponse": ".list_batches_response",
    "ListBatchesResponseObject": ".list_batches_response_object",
    "ListFilesResponse": ".list_files_response",
    "ListFineTuningJobCheckpointsResponse": ".list_fine_tuning_job_checkpoints_response",
    "ListFineTuningJobCheckpointsResponseObject": ".list_fine_tuning_job_checkpoints_response_object",
    "ListFineTuningJobEventsResponse": ".list_fine_tuning_job_events_response",
    "ListFineTuningJobEventsResponseObject": ".list_fine_tuning_job_events_response_object",
    "ListMessagesResponse": ".list_messages_response",
    "ListModelsResponse": ".list_models_response",
    "ListModelsResponseObject": ".list_models_response_object",
    "ListPaginatedFineTuningJobsResponse": ".list_paginated_fine_tuning_jobs_response",
    "ListPaginatedFineTuningJobsResponseObject": ".list_paginated_fine_tuning_jobs_response_object",
    "ListRunStepsResponse": ".list_run_steps_response",
    "ListRunsResponse": ".list_runs_response",
    "ListThreadsResponse": ".list_threads_response",
    "ListVectorStoreFilesResponse": ".list_vector_store_files_response",
    "ListVectorStoresResponse": ".list_vector_stores_response",
    "MessageContentImageFileObject": ".message_content_image_file_object",
    "MessageContentImageFileObjectImageFile": ".message_content_image_file_object_image_file",
    "MessageContentImageFileObjectImageFileDetail": ".message_content_image_file_object_image_file_detail",
    "MessageContentImageUrlObject": ".message_content_image_url_object",
    "MessageContentImageUrlObjectImageUrl": ".message_content_image_url_object_image_url",
    "MessageContentImageUrlObjectImageUrlDetail": ".message_content_image_url_object_image_url_detail",
    "MessageContentRefusalObject": ".message_content_refusal_object",
    "MessageContentTextAnnotationsFileCitationObject": ".message_content_text_annotations_file_citation_object",
    "MessageContentTextAnnotationsFileCitationObjectFileCitation": ".message_content_text_annotations_file_citation_object_file_citation",
    "MessageContentTextAnnotationsFilePathObject": ".message_content_text_annotations_file_path_object",
    "MessageContentTextAnnotationsFilePathObjectFilePath": ".message_content_text_annotations_file_path_object_file_path",
    "MessageContentTextObject": ".message_content_text_object",
    "MessageContentTextObjectText": ".message_content_text_object_text",
    "MessageContentTextObjectTextAnnotationsItem": ".message_content_text_object_text_annotations_item",
    "MessageContentTextObjectTextAnnotationsItem_FileCitation": ".message_content_text_object_text_annotations_item",
    "MessageContentTextObjectTextAnnotationsItem_FilePath": ".message_content_text_object_text_annotations_item",
    "MessageDeltaContentImageFileObject": ".message_delta_content_image_file_object",
    "MessageDeltaContentImageFileObjectImageFile": ".message_delta_content_image_file_object_image_file",
    "MessageDeltaContentImageFileObjectImageFileDetail": ".message_delta_content_image_file_object_image_file_detail",
    "MessageDeltaContentImageUrlObject": ".message_delta_content_image_url_object",
    "MessageDeltaContentImageUrlObjectImageUrl": ".message_delta_content_image_url_object_image_url",
    "MessageDeltaContentImageUrlObjectImageUrlDetail": ".message_delta_content_image_url_object_image_url_detail",
    "MessageDeltaContentRefusalObject": ".message_delta_content_refusal_object",
    "MessageDeltaContentTextAnnotationsFileCitationObject": ".message_delta_content_text_annotations_file_citation_object",
    "MessageDeltaContentTextAnnotationsFileCitationObjectFileCitation": ".message_delta_content_text_annotations_file_citation_object_file_citation",
    "MessageDeltaContentTextAnnotationsFilePathObject": ".message_delta_content_text_annotations_file_path_object",
    "MessageDeltaContentTextAnnotationsFilePathObjectFilePath": ".message_delta_content_text_annotations_file_path_object_file_path",
    "MessageDeltaContentTextObject": ".message_delta_content_text_object",
    "MessageDeltaContentTextObjectText": ".message_delta_content_text_object_text",
    "MessageDeltaContentTextObjectTextAnnotationsItem": ".message_delta_content_text_object_text_annotations_item",
    "MessageDeltaContentTextObjectTextAnnotationsItem_FileCitation": ".message_delta_content_text_object_text_annotations_item",
    "MessageDeltaContentTextObjectTextAnnotationsItem_FilePath": ".message_delta_content_text_object_text_annotations_item",
    "MessageDeltaObject": ".message_delta_object",
    "MessageDeltaObjectDelta": ".message_delta_object_delta",
    "MessageDeltaObjectDeltaContentItem": ".message_delta_object_delta_content_item",
    "MessageDeltaObjectDeltaContentItem_ImageFile": ".message_delta_object_delta_content_item",
    "MessageDeltaObjectDeltaContentItem_ImageUrl": ".message_delta_object_delta_content_item",
    "MessageDeltaObjectDeltaContentItem_Refusal": ".message_delta_object_delta_content_item",
    "MessageDeltaObjectDeltaContentItem_Text": ".message_delta_object_delta_content_item",
    "MessageDeltaObjectDeltaRole": ".message_delta_object_delta_role",
    "MessageDeltaObjectObject": ".message_delta_object_object",
    "MessageObject": ".message_object",
    "MessageObjectAttachmentsItem": ".message_object_attachments_item",
    "MessageObjectAttachmentsItemToolsItem": ".message_object_attachments_item_tools_item",
    "MessageObjectAttachmentsItemToolsItem_CodeInterpreter": ".message_object_attachments_item_tools_item",
    "MessageObjectAttachmentsItemToolsItem_FileSearch": ".message_object_attachments_item_tools_item",
    "MessageObjectContentItem": ".message_object_content_item",
    "MessageObjectContentItem_ImageFile": ".message_object_content_item",
    "MessageObjectContentItem_ImageUrl": ".message_object_content_item",
    "MessageObjectContentItem_Refusal": ".message_object_content_item",
    "MessageObjectContentItem_Text": ".message_object_content_item",
    "MessageObjectIncompleteDetails": ".message_object_incomplete_details",
    "MessageObjectIncompleteDetailsReason": ".message_object_incomplete_details_reason",
    "MessageObjectObject": ".message_object_object",
    "MessageObjectRole": ".message_object_role",
    "MessageObjectStatus": ".message_object_status",
    "MessageRequestContentTextObject": ".message_request_content_text_object",
    "MessageStreamEvent": ".message_stream_event",
    "MessageStreamEventThreadMessageCompleted": ".message_stream_event_thread_message_completed",
    "MessageStreamEventThreadMessageCreated": ".message_stream_event_thread_message_created",
    "MessageStreamEventThreadMessageDelta": ".message_stream_event_thread_message_delta",
    "MessageStreamEventThreadMessageInProgress": ".message_stream_event_thread_message_in_progress",
    "MessageStreamEventThreadMessageIncomplete": ".message_stream_event_thread_message_incomplete",
    "MessageStreamEvent_ThreadMessageCompleted": ".message_stream_event",
    "MessageStreamEvent_ThreadMessageCreated": ".message_stream_event",
    "MessageStreamEvent_ThreadMessageDelta": ".message_stream_event",
    "MessageStreamEvent_ThreadMessageInProgress": ".message_stream_event",
    "MessageStreamEvent_ThreadMessageIncomplete": ".message_stream_event",
    "Metadata": ".metadata",
    "Model": ".model",
    "ModelObject": ".model_object",
    "OpenAiFile": ".open_ai_file",
    "OpenAiFileObject": ".open_ai_file_object",
    "OpenAiFilePurpose": ".open_ai_file_purpose",
    "OtherChunkingStrategyResponseParam": ".other_chunking_strategy_response_param",
    "ParallelToolCalls": ".parallel_tool_calls",
    "PredictionContent": ".prediction_content",
    "PredictionContentContent": ".prediction_content_content",
    "PredictionContentType": ".prediction_content_type",
    "Project": ".project",
    "ProjectApiKey": ".project_api_key",
    "ProjectApiKeyDeleteResponse": ".project_api_key_delete_response",
    "ProjectApiKeyDeleteResponseObject": ".project_api_key_delete_response_object",
    "ProjectApiKeyListResponse": ".project_api_key_list_response",
    "ProjectApiKeyListResponseObject": ".project_api_key_list_response_object",
    "ProjectApiKeyObject": ".project_api_key_object",
    "ProjectApiKeyOwner": ".project_api_key_owner",
    "ProjectApiKeyOwnerType": ".project_api_key_owner_type",
    "ProjectListResponse": ".project_list_response",
    "ProjectListResponseObject": ".project_list_response_object",
    "ProjectObject": ".project_object",
    "ProjectRateLimit": ".project_rate_limit",
    "ProjectRateLimitListResponse": ".project_rate_limit_list_response",
    "ProjectRateLimitListResponseObject": ".project_rate_limit_list_response_object",
    "ProjectRateLimitObject": ".project_rate_limit_object",
    "ProjectServiceAccount": ".project_service_account",
    "ProjectServiceAccountApiKey": ".project_service_account_api_key",
    "ProjectServiceAccountApiKeyObject": ".project_service_account_api_key_object",
    "ProjectServiceAccountCreateResponse": ".project_service_account_create_response",
    "ProjectServiceAccountCreateResponseObject": ".project_service_account_create_response_object",
    "ProjectServiceAccountCreateResponseRole": ".project_service_account_create_response_role",
    "ProjectServiceAccountDeleteResponse": ".project_service_account_delete_response",
    "ProjectServiceAccountDeleteResponseObject": ".project_service_account_delete_response_object",
    "ProjectServiceAccountListResponse": ".project_service_account_list_response",
    "ProjectServiceAccountListResponseObject": ".project_service_account_list_response_object",
    "ProjectServiceAccountObject": ".project_service_account_object",
    "ProjectServiceAccountRole": ".project_service_account_role",
    "ProjectStatus": ".project_status",
    "ProjectUser": ".project_user",
    "ProjectUserDeleteResponse": ".project_user_delete_response",
    "ProjectUserDeleteResponseObject": ".project_user_delete_response_object",
    "ProjectUserListResponse": ".project_user_list_response",
    "ProjectUserObject": ".project_user_object",
    "ProjectUserRole": ".project_user_role",
    "RealtimeClientEventConversationItemCreate": ".realtime_client_event_conversation_item_create",
    "RealtimeClientEventConversationItemCreateType": ".realtime_client_event_conversation_item_create_type",
    "RealtimeClientEventConversationItemDelete": ".realtime_client_event_conversation_item_delete",
    "RealtimeClientEventConversationItemDeleteType": ".realtime_client_event_conversation_item_delete_type",
    "RealtimeClientEventConversationItemTruncate": ".realtime_client_event_conversation_item_truncate",
    "RealtimeClientEventConversationItemTruncateType": ".realtime_client_event_conversation_item_truncate_type",
    "RealtimeClientEventInputAudioBufferAppend": ".realtime_client_event_input_audio_buffer_append",
    "RealtimeClientEventInputAudioBufferAppendType": ".realtime_client_event_input_audio_buffer_append_type",
    "RealtimeClientEventInputAudioBufferClear": ".realtime_client_event_input_audio_buffer_clear",
    "RealtimeClientEventInputAudioBufferClearType": ".realtime_client_event_input_audio_buffer_clear_type",
    "RealtimeClientEventInputAudioBufferCommit": ".realtime_client_event_input_audio_buffer_commit",
    "RealtimeClientEventInputAudioBufferCommitType": ".realtime_client_event_input_audio_buffer_commit_type",
    "RealtimeClientEventResponseCancel": ".realtime_client_event_response_cancel",
    "RealtimeClientEventResponseCancelType": ".realtime_client_event_response_cancel_type",
    "RealtimeClientEventResponseCreate": ".realtime_client_event_response_create",
    "RealtimeClientEventResponseCreateType": ".realtime_client_event_response_create_type",
    "RealtimeClientEventSessionUpdate": ".realtime_client_event_session_update",
    "RealtimeClientEventSessionUpdateType": ".realtime_client_event_session_update_type",
    "RealtimeConversationItem": ".realtime_conversation_item",
    "RealtimeConversationItemContentItem": ".realtime_conversation_item_content_item",
    "RealtimeConversationItemContentItemType": ".realtime_conversation_item_content_item_type",
    "RealtimeConversationItemObject": ".realtime_conversation_item_object",
    "RealtimeConversationItemRole": ".realtime_conversation_item_role",
    "RealtimeConversationItemStatus": ".realtime_conversation_item_status",
    "RealtimeConversationItemType": ".realtime_conversation_item_type",
    "RealtimeConversationItemWithReference": ".realtime_conversation_item_with_reference",
    "RealtimeConversationItemWithReferenceContentItem": ".realtime_conversation_item_with_reference_content_item",
    "RealtimeConversationItemWithReferenceContentItemType": ".realtime_conversation_item_with_reference_content_item_type",
    "RealtimeConversationItemWithReferenceObject": ".realtime_conversation_item_with_reference_object",
    "RealtimeConversationItemWithReferenceRole": ".realtime_conversation_item_with_reference_role",
    "RealtimeConversationItemWithReferenceStatus": ".realtime_conversation_item_with_reference_status",
    "RealtimeConversationItemWithReferenceType": ".realtime_conversation_item_with_reference_type",
    "RealtimeResponse": ".realtime_response",
    "RealtimeResponseCreateParams": ".realtime_response_create_params",
    "RealtimeResponseCreateParamsConversation": ".realtime_response_create_params_conversation",
    "RealtimeResponseCreateParamsConversationOne": ".realtime_response_create_params_conversation_one",
    "RealtimeResponseCreateParamsMaxResponseOutputTokens": ".realtime_response_create_params_max_response_output_tokens",
    "RealtimeResponseCreateParamsMaxResponseOutputTokensOne": ".realtime_response_create_params_max_response_output_tokens_one",
    "RealtimeResponseCreateParamsModalitiesItem": ".realtime_response_create_params_modalities_item",
    "RealtimeResponseCreateParamsOutputAudioFormat": ".realtime_response_create_params_output_audio_format",
    "RealtimeResponseCreateParamsToolsItem": ".realtime_response_create_params_tools_item",
    "RealtimeResponseCreateParamsToolsItemType": ".realtime_response_create_params_tools_item_type",
    "RealtimeResponseCreateParamsVoice": ".realtime_response_create_params_voice",
    "RealtimeResponseMaxOutputTokens": ".realtime_response_max_output_tokens",
    "RealtimeResponseMaxOutputTokensOne": ".realtime_response_max_output_tokens_one",
    "RealtimeResponseModalitiesItem": ".realtime_response_modalities_item",
    "RealtimeResponseObject": ".realtime_response_object",
    "RealtimeResponseOutputAudioFormat": ".realtime_response_output_audio_format",
    "RealtimeResponseStatus": ".realtime_response_status",
    "RealtimeResponseStatusDetails": ".realtime_response_status_details",
    "RealtimeResponseStatusDetailsError": ".realtime_response_status_details_error",
    "RealtimeResponseStatusDetailsReason": ".realtime_response_status_details_reason",
    "RealtimeResponseStatusDetailsType": ".realtime_response_status_details_type",
    "RealtimeResponseUsage": ".realtime_response_usage",
    "RealtimeResponseUsageInputTokenDetails": ".realtime_response_usage_input_token_details",
    "RealtimeResponseUsageOutputTokenDetails": ".realtime_response_usage_output_token_details",
    "RealtimeResponseVoice": ".realtime_response_voice",
    "RealtimeServerEventConversationCreated": ".realtime_server_event_conversation_created",
    "RealtimeServerEventConversationCreatedConversation": ".realtime_server_event_conversation_created_conversation",
    "RealtimeServerEventConversationCreatedType": ".realtime_server_event_conversation_created_type",
    "RealtimeServerEventConversationItemCreated": ".realtime_server_event_conversation_item_created",
    "RealtimeServerEventConversationItemCreatedType": ".realtime_server_event_conversation_item_created_type",
    "RealtimeServerEventConversationItemDeleted": ".realtime_server_event_conversation_item_deleted",
    "RealtimeServerEventConversationItemDeletedType": ".realtime_server_event_conversation_item_deleted_type",
    "RealtimeServerEventConversationItemInputAudioTranscriptionCompleted": ".realtime_server_event_conversation_item_input_audio_transcription_completed",
    "RealtimeServerEventConversationItemInputAudioTranscriptionCompletedType": ".realtime_server_event_conversation_item_input_audio_transcription_completed_type",
    "RealtimeServerEventConversationItemInputAudioTranscriptionFailed": ".realtime_server_event_conversation_item_input_audio_transcription_failed",
    "RealtimeServerEventConversationItemInputAudioTranscriptionFailedError": ".realtime_server_event_conversation_item_input_audio_transcription_failed_error",
    "RealtimeServerEventConversationItemInputAudioTranscriptionFailedType": ".realtime_server_event_conversation_item_input_audio_transcription_failed_type",
    "RealtimeServerEventConversationItemTruncated": ".realtime_server_event_conversation_item_truncated",
    "RealtimeServerEventConversationItemTruncatedType": ".realtime_server_event_conversation_item_truncated_type",
    "RealtimeServerEventError": ".realtime_server_event_error",
    "RealtimeServerEventErrorError": ".realtime_server_event_error_error",
    "RealtimeServerEventErrorType": ".realtime_server_event_error_type",
    "RealtimeServerEventInputAudioBufferCleared": ".realtime_server_event_input_audio_buffer_cleared",
    "RealtimeServerEventInputAudioBufferClearedType": ".realtime_server_event_input_audio_buffer_cleared_type",
    "RealtimeServerEventInputAudioBufferCommitted": ".realtime_server_event_input_audio_buffer_committed",
    "RealtimeServerEventInputAudioBufferCommittedType": ".realtime_server_event_input_audio_buffer_committed_type",
    "RealtimeServerEventInputAudioBufferSpeechStarted": ".realtime_server_event_input_audio_buffer_speech_started",
    "RealtimeServerEventInputAudioBufferSpeechStartedType": ".realtime_server_event_input_audio_buffer_speech_started_type",
    "RealtimeServerEventInputAudioBufferSpeechStopped": ".realtime_server_event_input_audio_buffer_speech_stopped",
    "RealtimeServerEventInputAudioBufferSpeechStoppedType": ".realtime_server_event_input_audio_buffer_speech_stopped_type",
    "RealtimeServerEventRateLimitsUpdated": ".realtime_server_event_rate_limits_updated",
    "RealtimeServerEventRateLimitsUpdatedRateLimitsItem": ".realtime_server_event_rate_limits_updated_rate_limits_item",
    "RealtimeServerEventRateLimitsUpdatedRateLimitsItemName": ".realtime_server_event_rate_limits_updated_rate_limits_item_name",
    "RealtimeServerEventRateLimitsUpdatedType": ".realtime_server_event_rate_limits_updated_type",
    "RealtimeServerEventResponseAudioDelta": ".realtime_server_event_response_audio_delta",
    "RealtimeServerEventResponseAudioDeltaType": ".realtime_server_event_response_audio_delta_type",
    "RealtimeServerEventResponseAudioDone": ".realtime_server_event_response_audio_done",
    "RealtimeServerEventResponseAudioDoneType": ".realtime_server_event_response_audio_done_type",
    "RealtimeServerEventResponseAudioTranscriptDelta": ".realtime_server_event_response_audio_transcript_delta",
    "RealtimeServerEventResponseAudioTranscriptDeltaType": ".realtime_server_event_response_audio_transcript_delta_type",
    "RealtimeServerEventResponseAudioTranscriptDone": ".realtime_server_event_response_audio_transcript_done",
    "RealtimeServerEventResponseAudioTranscriptDoneType": ".realtime_server_event_response_audio_transcript_done_type",
    "RealtimeServerEventResponseContentPartAdded": ".realtime_server_event_response_content_part_added",
    "RealtimeServerEventResponseContentPartAddedPart": ".realtime_server_event_response_content_part_added_part",
    "RealtimeServerEventResponseContentPartAddedPartType": ".realtime_server_event_response_content_part_added_part_type",
    "RealtimeServerEventResponseContentPartAddedType": ".realtime_server_event_response_content_part_added_type",
    "RealtimeServerEventResponseContentPartDone": ".realtime_server_event_response_content_part_done",
    "RealtimeServerEventResponseContentPartDonePart": ".realtime_server_event_response_content_part_done_part",
    "RealtimeServerEventResponseContentPartDonePartType": ".realtime_server_event_response_content_part_done_part_type",
    "RealtimeServerEventResponseContentPartDoneType": ".realtime_server_event_response_content_part_done_type",
    "RealtimeServerEventResponseCreated": ".realtime_server_event_response_created",
    "RealtimeServerEventResponseCreatedType": ".realtime_server_event_response_created_type",
    "RealtimeServerEventResponseDone": ".realtime_server_event_response_done",
    "RealtimeServerEventResponseDoneType": ".realtime_server_event_response_done_type",
    "RealtimeServerEventResponseFunctionCallArgumentsDelta": ".realtime_server_event_response_function_call_arguments_delta",
    "RealtimeServerEventResponseFunctionCallArgumentsDeltaType": ".realtime_server_event_response_function_call_arguments_delta_type",
    "RealtimeServerEventResponseFunctionCallArgumentsDone": ".realtime_server_event_response_function_call_arguments_done",
    "RealtimeServerEventResponseFunctionCallArgumentsDoneType": ".realtime_server_event_response_function_call_arguments_done_type",
    "RealtimeServerEventResponseOutputItemAdded": ".realtime_server_event_response_output_item_added",
    "RealtimeServerEventResponseOutputItemAddedType": ".realtime_server_event_response_output_item_added_type",
    "RealtimeServerEventResponseOutputItemDone": ".realtime_server_event_response_output_item_done",
    "RealtimeServerEventResponseOutputItemDoneType": ".realtime_server_event_response_output_item_done_type",
    "RealtimeServerEventResponseTextDelta": ".realtime_server_event_response_text_delta",
    "RealtimeServerEventResponseTextDeltaType": ".realtime_server_event_response_text_delta_type",
    "RealtimeServerEventResponseTextDone": ".realtime_server_event_response_text_done",
    "RealtimeServerEventResponseTextDoneType": ".realtime_server_event_response_text_done_type",
    "RealtimeServerEventSessionCreated": ".realtime_server_event_session_created",
    "RealtimeServerEventSessionCreatedType": ".realtime_server_event_session_created_type",
    "RealtimeServerEventSessionUpdated": ".realtime_server_event_session_updated",
    "RealtimeServerEventSessionUpdatedType": ".realtime_server_event_session_updated_type",
    "RealtimeSession": ".realtime_session",
    "RealtimeSessionCreateRequest": ".realtime_session_create_request",
    "RealtimeSessionCreateRequestInputAudioFormat": ".realtime_session_create_request_input_audio_format",
    "RealtimeSessionCreateRequestInputAudioTranscription": ".realtime_session_create_request_input_audio_transcription",
    "RealtimeSessionCreateRequestMaxResponseOutputTokens": ".realtime_session_create_request_max_response_output_tokens",
    "RealtimeSessionCreateRequestMaxResponseOutputTokensOne": ".realtime_session_create_request_max_response_output_tokens_one",
    "RealtimeSessionCreateRequestModel": ".realtime_session_create_request_model",
    "RealtimeSessionCreateRequestOutputAudioFormat": ".realtime_session_create_request_output_audio_format",
    "RealtimeSessionCreateRequestToolsItem": ".realtime_session_create_request_tools_item",
    "RealtimeSessionCreateRequestToolsItemType": ".realtime_session_create_request_tools_item_type",
    "RealtimeSessionCreateRequestTurnDetection": ".realtime_session_create_request_turn_detection",
    "RealtimeSessionCreateRequestVoice": ".realtime_session_create_request_voice",
    "RealtimeSessionCreateResponse": ".realtime_session_create_response",
    "RealtimeSessionCreateResponseClientSecret": ".realtime_session_create_response_client_secret",
    "RealtimeSessionCreateResponseInputAudioTranscription": ".realtime_session_create_response_input_audio_transcription",
    "RealtimeSessionCreateResponseMaxResponseOutputTokens": ".realtime_session_create_response_max_response_output_tokens",
    "RealtimeSessionCreateResponseMaxResponseOutputTokensOne": ".realtime_session_create_response_max_response_output_tokens_one",
    "RealtimeSessionCreateResponseToolsItem": ".realtime_session_create_response_tools_item",
    "RealtimeSessionCreateResponseToolsItemType": ".realtime_session_create_response_tools_item_type",
    "RealtimeSessionCreateResponseTurnDetection": ".realtime_session_create_response_turn_detection",
    "RealtimeSessionCreateResponseVoice": ".realtime_session_create_response_voice",
    "RealtimeSessionInputAudioFormat": ".realtime_session_input_audio_format",
    "RealtimeSessionInputAudioTranscription": ".realtime_session_input_audio_transcription",
    "RealtimeSessionMaxResponseOutputTokens": ".realtime_session_max_response_output_tokens",
    "RealtimeSessionMaxResponseOutputTokensOne": ".realtime_session_max_response_output_tokens_one",
    "RealtimeSessionModel": ".realtime_session_model",
    "RealtimeSessionModelOne": ".realtime_session_model_one",
    "RealtimeSessionOutputAudioFormat": ".realtime_session_output_audio_format",
    "RealtimeSessionToolsItem": ".realtime_session_tools_item",
    "RealtimeSessionToolsItemType": ".realtime_session_tools_item_type",
    "RealtimeSessionTurnDetection": ".realtime_session_turn_detection",
    "RealtimeSessionTurnDetectionType": ".realtime_session_turn_detection_type",
    "RealtimeSessionVoice": ".realtime_session_voice",
    "ReasoningEffort": ".reasoning_effort",
    "ResponseFormatJsonObject": ".response_format_json_object",
    "ResponseFormatJsonObjectType": ".response_format_json_object_type",
    "ResponseFormatJsonSchema": ".response_format_json_schema",
    "ResponseFormatJsonSchemaJsonSchema": ".response_format_json_schema_json_schema",
    "ResponseFormatJsonSchemaSchema": ".response_format_json_schema_schema",
    "ResponseFormatJsonSchemaType": ".response_format_json_schema_type",
    "ResponseFormatText": ".response_format_text",
    "ResponseFormatTextType": ".response_format_text_type",
    "RunCompletionUsage": ".run_completion_usage",
    "RunObject": ".run_object",
    "RunObjectIncompleteDetails": ".run_object_incomplete_details",
    "RunObjectIncompleteDetailsReason": ".run_object_incomplete_details_reason",
    "RunObjectLastError": ".run_object_last_error",
    "RunObjectLastErrorCode": ".run_object_last_error_code",
    "RunObjectObject": ".run_object_object",
    "RunObjectRequiredAction": ".run_object_required_action",
    "RunObjectRequiredActionSubmitToolOutputs": ".run_object_required_action_submit_tool_outputs",
    "RunObjectRequiredActionType": ".run_object_required_action_type",
    "RunObjectResponseFormat": ".run_object_response_format",
    "RunObjectResponseFormatZero": ".run_object_response_format_zero",
    "RunObjectStatus": ".run_object_status",
    "RunObjectToolChoice": ".run_object_tool_choice",
    "RunObjectToolChoiceZero": ".run_object_tool_choice_zero",
    "RunObjectToolsItem": ".run_object_tools_item",
    "RunObjectToolsItem_CodeInterpreter": ".run_object_tools_item",
    "RunObjectToolsItem_FileSearch": ".run_object_tools_item",
    "RunObjectToolsItem_Function": ".run_object_tools_item",
    "RunObjectTruncationStrategy": ".run_object_truncation_strategy",
    "RunObjectTruncationStrategyType": ".run_object_truncation_strategy_type",
    "RunStepCompletionUsage": ".run_step_completion_usage",
    "RunStepDeltaObject": ".run_step_delta_object",
    "RunStepDeltaObjectDelta": ".run_step_delta_object_delta",
    "RunStepDeltaObjectDeltaStepDetails": ".run_step_delta_object_delta_step_details",
    "RunStepDeltaObjectDeltaStepDetails_MessageCreation": ".run_step_delta_object_delta_step_details",
    "RunStepDeltaObjectDeltaStepDetails_ToolCalls": ".run_step_delta_object_delta_step_details",
    "RunStepDeltaObjectObject": ".run_step_delta_object_object",
    "RunStepDeltaStepDetailsMessageCreationObject": ".run_step_delta_step_details_message_creation_object",
    "RunStepDeltaStepDetailsMessageCreationObjectMessageCreation": ".run_step_delta_step_details_message_creation_object_message_creation",
    "RunStepDeltaStepDetailsToolCallsCodeObject": ".run_step_delta_step_details_tool_calls_code_object",
    "RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreter": ".run_step_delta_step_details_tool_calls_code_object_code_interpreter",
    "RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem": ".run_step_delta_step_details_tool_calls_code_object_code_interpreter_outputs_item",
    "RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Image": ".run_step_delta_step_details_tool_calls_code_object_code_interpreter_outputs_item",
    "RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Logs": ".run_step_delta_step_details_tool_calls_code_object_code_interpreter_outputs_item",
    "RunStepDeltaStepDetailsToolCallsCodeOutputImageObject": ".run_step_delta_step_details_tool_calls_code_output_image_object",
    "RunStepDeltaStepDetailsToolCallsCodeOutputImageObjectImage": ".run_step_delta_step_details_tool_calls_code_output_image_object_image",
    "RunStepDeltaStepDetailsToolCallsCodeOutputLogsObject": ".run_step_delta_step_details_tool_calls_code_output_logs_object",
    "RunStepDeltaStepDetailsToolCallsFileSearchObject": ".run_step_delta_step_details_tool_calls_file_search_object",
    "RunStepDeltaStepDetailsToolCallsFunctionObject": ".run_step_delta_step_details_tool_calls_function_object",
    "RunStepDeltaStepDetailsToolCallsFunctionObjectFunction": ".run_step_delta_step_details_tool_calls_function_object_function",
    "RunStepDeltaStepDetailsToolCallsObject": ".run_step_delta_step_details_tool_calls_object",
    "RunStepDeltaStepDetailsToolCallsObjectToolCallsItem": ".run_step_delta_step_details_tool_calls_object_tool_calls_item",
    "RunStepDeltaStepDetailsToolCallsObjectToolCallsItem_CodeInterpreter": ".run_step_delta_step_details_tool_calls_object_tool_calls_item",
    "RunStepDeltaStepDetailsToolCallsObjectToolCallsItem_FileSearch": ".run_step_delta_step_details_tool_calls_object_tool_calls_item",
    "RunStepDeltaStepDetailsToolCallsObjectToolCallsItem_Function": ".run_step_delta_step_details_tool_calls_object_tool_calls_item",
    "RunStepDetailsMessageCreationObject": ".run_step_details_message_creation_object",
    "RunStepDetailsMessageCreationObjectMessageCreation": ".run_step_details_message_creation_object_message_creation",
    "RunStepDetailsToolCallsCodeObject": ".run_step_details_tool_calls_code_object",
    "RunStepDetailsToolCallsCodeObjectCodeInterpreter": ".run_step_details_tool_calls_code_object_code_interpreter",
    "RunStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem": ".run_step_details_tool_calls_code_object_code_interpreter_outputs_item",
    "RunStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Image": ".run_step_details_tool_calls_code_object_code_interpreter_outputs_item",
    "RunStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Logs": ".run_step_details_tool_calls_code_object_code_interpreter_outputs_item",
    "RunStepDetailsToolCallsCodeOutputImageObject": ".run_step_details_tool_calls_code_output_image_object",
    "RunStepDetailsToolCallsCodeOutputImageObjectImage": ".run_step_details_tool_calls_code_output_image_object_image",
    "RunStepDetailsToolCallsCodeOutputLogsObject": ".run_step_details_tool_calls_code_output_logs_object",
    "RunStepDetailsToolCallsFileSearchObject": ".run_step_details_tool_calls_file_search_object",
    "RunStepDetailsToolCallsFileSearchObjectFileSearch": ".run_step_details_tool_calls_file_search_object_file_search",
    "RunStepDetailsToolCallsFileSearchRankingOptionsObject": ".run_step_details_tool_calls_file_search_ranking_options_object",
    "RunStepDetailsToolCallsFileSearchRankingOptionsObjectRanker": ".run_step_details_tool_calls_file_search_ranking_options_object_ranker",
    "RunStepDetailsToolCallsFileSearchResultObject": ".run_step_details_tool_calls_file_search_result_object",
    "RunStepDetailsToolCallsFileSearchResultObjectContentItem": ".run_step_details_tool_calls_file_search_result_object_content_item",
    "RunStepDetailsToolCallsFileSearchResultObjectContentItemType": ".run_step_details_tool_calls_file_search_result_object_content_item_type",
    "RunStepDetailsToolCallsFunctionObject": ".run_step_details_tool_calls_function_object",
    "RunStepDetailsToolCallsFunctionObjectFunction": ".run_step_details_tool_calls_function_object_function",
    "RunStepDetailsToolCallsObject": ".run_step_details_tool_calls_object",
    "RunStepDetailsToolCallsObjectToolCallsItem": ".run_step_details_tool_calls_object_tool_calls_item",
    "RunStepDetailsToolCallsObjectToolCallsItem_CodeInterpreter": ".run_step_details_tool_calls_object_tool_calls_item",
    "RunStepDetailsToolCallsObjectToolCallsItem_FileSearch": ".run_step_details_tool_calls_object_tool_calls_item",
    "RunStepDetailsToolCallsObjectToolCallsItem_Function": ".run_step_details_tool_calls_object_tool_calls_item",
    "RunStepObject": ".run_step_object",
    "RunStepObjectLastError": ".run_step_object_last_error",
    "RunStepObjectLastErrorCode": ".run_step_object_last_error_code",
    "RunStepObjectObject": ".run_step_object_object",
    "RunStepObjectStatus": ".run_step_object_status",
    "RunStepObjectStepDetails": ".run_step_object_step_details",
    "RunStepObjectStepDetails_MessageCreation": ".run_step_object_step_details",
    "RunStepObjectStepDetails_ToolCalls": ".run_step_object_step_details",
    "RunStepObjectType": ".run_step_object_type",
    "RunStepStreamEvent": ".run_step_stream_event",
    "RunStepStreamEventThreadRunStepCancelled": ".run_step_stream_event_thread_run_step_cancelled",
    "RunStepStreamEventThreadRunStepCompleted": ".run_step_stream_event_thread_run_step_completed",
    "RunStepStreamEventThreadRunStepCreated": ".run_step_stream_event_thread_run_step_created",
    "RunStepStreamEventThreadRunStepDelta": ".run_step_stream_event_thread_run_step_delta",
    "RunStepStreamEventThreadRunStepExpired": ".run_step_stream_event_thread_run_step_expired",
    "RunStepStreamEventThreadRunStepFailed": ".run_step_stream_event_thread_run_step_failed",
    "RunStepStreamEventThreadRunStepInProgress": ".run_step_stream_event_thread_run_step_in_progress",
    "RunStepStreamEvent_ThreadRunStepCancelled": ".run_step_stream_event",
    "RunStepStreamEvent_ThreadRunStepCompleted": ".run_step_stream_event",
    "RunStepStreamEvent_ThreadRunStepCreated": ".run_step_stream_event",
    "RunStepStreamEvent_ThreadRunStepDelta": ".run_step_stream_event",
    "RunStepStreamEvent_ThreadRunStepExpired": ".run_step_stream_event",
    "RunStepStreamEvent_ThreadRunStepFailed": ".run_step_stream_event",
    "RunStepStreamEvent_ThreadRunStepInProgress": ".run_step_stream_event",
    "RunStreamEvent": ".run_stream_event",
    "RunStreamEventThreadRunCancelled": ".run_stream_event_thread_run_cancelled",
    "RunStreamEventThreadRunCancelling": ".run_stream_event_thread_run_cancelling",
    "RunStreamEventThreadRunCompleted": ".run_stream_event_thread_run_completed",
    "RunStreamEventThreadRunCreated": ".run_stream_event_thread_run_created",
    "RunStreamEventThreadRunExpired": ".run_stream_event_thread_run_expired",
    "RunStreamEventThreadRunFailed": ".run_stream_event_thread_run_failed",
    "RunStreamEventThreadRunInProgress": ".run_stream_event_thread_run_in_progress",
    "RunStreamEventThreadRunIncomplete": ".run_stream_event_thread_run_incomplete",
    "RunStreamEventThreadRunQueued": ".run_stream_event_thread_run_queued",
    "RunStreamEventThreadRunRequiresAction": ".run_stream_event_thread_run_requires_action",
    "RunStreamEvent_ThreadRunCancelled": ".run_stream_event",
    "RunStreamEvent_ThreadRunCancelling": ".run_stream_event",
    "RunStreamEvent_ThreadRunCompleted": ".run_stream_event",
    "RunStreamEvent_ThreadRunCreated": ".run_stream_event",
    "RunStreamEvent_ThreadRunExpired": ".run_stream_event",
    "RunStreamEvent_ThreadRunFailed": ".run_stream_event",
    "RunStreamEvent_ThreadRunInProgress": ".run_stream_event",
    "RunStreamEvent_ThreadRunIncomplete": ".run_stream_event",
    "RunStreamEvent_ThreadRunQueued": ".run_stream_event",
    "RunStreamEvent_ThreadRunRequiresAction": ".run_stream_event",
    "RunToolCallObject": ".run_tool_call_object",
    "RunToolCallObjectFunction": ".run_tool_call_object_function",
    "RunToolCallObjectType": ".run_tool_call_object_type",
    "StaticChunkingStrategy": ".static_chunking_strategy",
    "StaticChunkingStrategyRequestParam": ".static_chunking_strategy_request_param",
    "StaticChunkingStrategyResponseParam": ".static_chunking_strategy_response_param",
    "ThreadObject": ".thread_object",
    "ThreadObjectObject": ".thread_object_object",
    "ThreadObjectToolResources": ".thread_object_tool_resources",
    "ThreadObjectToolResourcesCodeInterpreter": ".thread_object_tool_resources_code_interpreter",
    "ThreadObjectToolResourcesFileSearch": ".thread_object_tool_resources_file_search",
    "ThreadStreamEvent": ".thread_stream_event",
    "ThreadStreamEventEvent": ".thread_stream_event_event",
    "TranscriptionSegment": ".transcription_segment",
    "TranscriptionWord": ".transcription_word",
    "TruncationObject": ".truncation_object",
    "TruncationObjectType": ".truncation_object_type",
    "Upload": ".upload",
    "UploadFile": ".upload_file",
    "UploadFileObject": ".upload_file_object",
    "UploadFilePurpose": ".upload_file_purpose",
    "UploadObject": ".upload_object",
    "UploadPart": ".upload_part",
    "UploadPartObject": ".upload_part_object",
    "UploadStatus": ".upload_status",
    "UsageAudioSpeechesResult": ".usage_audio_speeches_result",
    "UsageAudioTranscriptionsResult": ".usage_audio_transcriptions_result",
    "UsageCodeInterpreterSessionsResult": ".usage_code_interpreter_sessions_result",
    "UsageCompletionsResult": ".usage_completions_result",
    "UsageEmbeddingsResult": ".usage_embeddings_result",
    "UsageImagesResult": ".usage_images_result",
    "UsageModerationsResult": ".usage_moderations_result",
    "UsageResponse": ".usage_response",
    "UsageResponseObject": ".usage_response_object",
    "UsageTimeBucket": ".usage_time_bucket",
    "UsageTimeBucketObject": ".usage_time_bucket_object",
    "UsageTimeBucketResultItem": ".usage_time_bucket_result_item",
    "UsageTimeBucketResultItem_OrganizationCostsResult": ".usage_time_bucket_result_item",
    "UsageTimeBucketResultItem_OrganizationUsageAudioSpeechesResult": ".usage_time_bucket_result_item",
    "UsageTimeBucketResultItem_OrganizationUsageAudioTranscriptionsResult": ".usage_time_bucket_result_item",
    "UsageTimeBucketResultItem_OrganizationUsageCodeInterpreterSessionsResult": ".usage_time_bucket_result_item",
    "UsageTimeBucketResultItem_OrganizationUsageCompletionsResult": ".usage_time_bucket_result_item",
    "UsageTimeBucketResultItem_OrganizationUsageEmbeddingsResult": ".usage_time_bucket_result_item",
    "UsageTimeBucketResultItem_OrganizationUsageImagesResult": ".usage_time_bucket_result_item",
    "UsageTimeBucketResultItem_OrganizationUsageModerationsResult": ".usage_time_bucket_result_item",
    "UsageTimeBucketResultItem_OrganizationUsageVectorStoresResult": ".usage_time_bucket_result_item",
    "UsageVectorStoresResult": ".usage_vector_stores_result",
    "User": ".user",
    "UserDeleteResponse": ".user_delete_response",
    "UserDeleteResponseObject": ".user_delete_response_object",
    "UserListResponse": ".user_list_response",
    "UserListResponseObject": ".user_list_response_object",
    "UserObject": ".user_object",
    "UserRole": ".user_role",
    "VectorStoreExpirationAfter": ".vector_store_expiration_after",
    "VectorStoreExpirationAfterAnchor": ".vector_store_expiration_after_anchor",
    "VectorStoreFileBatchObject": ".vector_store_file_batch_object",
    "VectorStoreFileBatchObjectFileCounts": ".vector_store_file_batch_object_file_counts",
    "VectorStoreFileBatchObjectObject": ".vector_store_file_batch_object_object",
    "VectorStoreFileBatchObjectStatus": ".vector_store_file_batch_object_status",
    "VectorStoreFileObject": ".vector_store_file_object",
    "VectorStoreFileObjectChunkingStrategy": ".vector_store_file_object_chunking_strategy",
    "VectorStoreFileObjectChunkingStrategy_Other": ".vector_store_file_object_chunking_strategy",
    "VectorStoreFileObjectChunkingStrategy_Static": ".vector_store_file_object_chunking_strategy",
    "VectorStoreFileObjectLastError": ".vector_store_file_object_last_error",
    "VectorStoreFileObjectLastErrorCode": ".vector_store_file_object_last_error_code",
    "VectorStoreFileObjectObject": ".vector_store_file_object_object",
    "VectorStoreFileObjectStatus": ".vector_store_file_object_status",
    "VectorStoreObject": ".vector_store_object",
    "VectorStoreObjectFileCounts": ".vector_store_object_file_counts",
    "VectorStoreObjectObject": ".vector_store_object_object",
    "VectorStoreObjectStatus": ".vector_store_object_status",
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
    "AdminApiKey",
    "AdminApiKeyOwner",
    "AdminApiKeysDeleteResponse",
    "AdminApiKeysListRequestOrder",
    "ApiKeyList",
    "AssistantObject",
    "AssistantObjectObject",
    "AssistantObjectResponseFormat",
    "AssistantObjectResponseFormatZero",
    "AssistantObjectToolResources",
    "AssistantObjectToolResourcesCodeInterpreter",
    "AssistantObjectToolResourcesFileSearch",
    "AssistantObjectToolsItem",
    "AssistantObjectToolsItem_CodeInterpreter",
    "AssistantObjectToolsItem_FileSearch",
    "AssistantObjectToolsItem_Function",
    "AssistantStreamEvent",
    "AssistantSupportedModels",
    "AssistantToolsCode",
    "AssistantToolsFileSearch",
    "AssistantToolsFileSearchFileSearch",
    "AssistantToolsFileSearchTypeOnly",
    "AssistantToolsFunction",
    "AssistantsApiResponseFormatOption",
    "AssistantsApiResponseFormatOptionZero",
    "AssistantsApiToolChoiceOption",
    "AssistantsApiToolChoiceOptionZero",
    "AssistantsNamedToolChoice",
    "AssistantsNamedToolChoiceFunction",
    "AssistantsNamedToolChoiceType",
    "AudioResponseFormat",
    "AuditLog",
    "AuditLogActor",
    "AuditLogActorApiKey",
    "AuditLogActorApiKeyType",
    "AuditLogActorServiceAccount",
    "AuditLogActorSession",
    "AuditLogActorType",
    "AuditLogActorUser",
    "AuditLogApiKeyCreated",
    "AuditLogApiKeyCreatedData",
    "AuditLogApiKeyDeleted",
    "AuditLogApiKeyUpdated",
    "AuditLogApiKeyUpdatedChangesRequested",
    "AuditLogEventType",
    "AuditLogInviteAccepted",
    "AuditLogInviteDeleted",
    "AuditLogInviteSent",
    "AuditLogInviteSentData",
    "AuditLogLoginFailed",
    "AuditLogLogoutFailed",
    "AuditLogOrganizationUpdated",
    "AuditLogOrganizationUpdatedChangesRequested",
    "AuditLogOrganizationUpdatedChangesRequestedSettings",
    "AuditLogProject",
    "AuditLogProjectArchived",
    "AuditLogProjectCreated",
    "AuditLogProjectCreatedData",
    "AuditLogProjectUpdated",
    "AuditLogProjectUpdatedChangesRequested",
    "AuditLogRateLimitDeleted",
    "AuditLogRateLimitUpdated",
    "AuditLogRateLimitUpdatedChangesRequested",
    "AuditLogServiceAccountCreated",
    "AuditLogServiceAccountCreatedData",
    "AuditLogServiceAccountDeleted",
    "AuditLogServiceAccountUpdated",
    "AuditLogServiceAccountUpdatedChangesRequested",
    "AuditLogUserAdded",
    "AuditLogUserAddedData",
    "AuditLogUserDeleted",
    "AuditLogUserUpdated",
    "AuditLogUserUpdatedChangesRequested",
    "AutoChunkingStrategyRequestParam",
    "Batch",
    "BatchErrors",
    "BatchErrorsDataItem",
    "BatchObject",
    "BatchRequestCounts",
    "BatchRequestInput",
    "BatchRequestInputMethod",
    "BatchRequestOutput",
    "BatchRequestOutputError",
    "BatchRequestOutputResponse",
    "BatchStatus",
    "CancelUploadRequest",
    "ChatCompletionFunctionCallOption",
    "ChatCompletionMessageToolCall",
    "ChatCompletionMessageToolCallChunk",
    "ChatCompletionMessageToolCallChunkFunction",
    "ChatCompletionMessageToolCallChunkType",
    "ChatCompletionMessageToolCallFunction",
    "ChatCompletionMessageToolCallType",
    "ChatCompletionMessageToolCalls",
    "ChatCompletionModalities",
    "ChatCompletionModalitiesItem",
    "ChatCompletionNamedToolChoice",
    "ChatCompletionNamedToolChoiceFunction",
    "ChatCompletionNamedToolChoiceType",
    "ChatCompletionRequestAssistantMessage",
    "ChatCompletionRequestAssistantMessageAudio",
    "ChatCompletionRequestAssistantMessageContent",
    "ChatCompletionRequestAssistantMessageContentPart",
    "ChatCompletionRequestAssistantMessageContentPart_Refusal",
    "ChatCompletionRequestAssistantMessageContentPart_Text",
    "ChatCompletionRequestAssistantMessageRole",
    "ChatCompletionRequestDeveloperMessage",
    "ChatCompletionRequestDeveloperMessageContent",
    "ChatCompletionRequestMessage",
    "ChatCompletionRequestMessageContentPartAudio",
    "ChatCompletionRequestMessageContentPartAudioInputAudio",
    "ChatCompletionRequestMessageContentPartAudioInputAudioFormat",
    "ChatCompletionRequestMessageContentPartImage",
    "ChatCompletionRequestMessageContentPartImageImageUrl",
    "ChatCompletionRequestMessageContentPartImageImageUrlDetail",
    "ChatCompletionRequestMessageContentPartRefusal",
    "ChatCompletionRequestMessageContentPartText",
    "ChatCompletionRequestMessageContentPartTextType",
    "ChatCompletionRequestMessage_Assistant",
    "ChatCompletionRequestMessage_Developer",
    "ChatCompletionRequestMessage_System",
    "ChatCompletionRequestMessage_Tool",
    "ChatCompletionRequestMessage_User",
    "ChatCompletionRequestSystemMessage",
    "ChatCompletionRequestSystemMessageContent",
    "ChatCompletionRequestSystemMessageContentPart",
    "ChatCompletionRequestSystemMessageRole",
    "ChatCompletionRequestToolMessage",
    "ChatCompletionRequestToolMessageContent",
    "ChatCompletionRequestToolMessageContentPart",
    "ChatCompletionRequestToolMessageRole",
    "ChatCompletionRequestUserMessage",
    "ChatCompletionRequestUserMessageContent",
    "ChatCompletionRequestUserMessageContentPart",
    "ChatCompletionRequestUserMessageContentPart_ImageUrl",
    "ChatCompletionRequestUserMessageContentPart_InputAudio",
    "ChatCompletionRequestUserMessageContentPart_Text",
    "ChatCompletionRequestUserMessageRole",
    "ChatCompletionResponseMessage",
    "ChatCompletionResponseMessageAudio",
    "ChatCompletionResponseMessageRole",
    "ChatCompletionRole",
    "ChatCompletionStreamOptions",
    "ChatCompletionStreamResponseDelta",
    "ChatCompletionStreamResponseDeltaRole",
    "ChatCompletionTokenLogprob",
    "ChatCompletionTokenLogprobTopLogprobsItem",
    "ChatCompletionTool",
    "ChatCompletionToolChoiceOption",
    "ChatCompletionToolChoiceOptionZero",
    "ChatCompletionToolType",
    "ChunkingStrategyRequestParam",
    "ChunkingStrategyRequestParam_Auto",
    "ChunkingStrategyRequestParam_Static",
    "CompletionUsage",
    "CompletionUsageCompletionTokensDetails",
    "CompletionUsagePromptTokensDetails",
    "CostsResult",
    "CostsResultAmount",
    "CreateChatCompletionFunctionResponse",
    "CreateChatCompletionFunctionResponseChoicesItem",
    "CreateChatCompletionFunctionResponseChoicesItemFinishReason",
    "CreateChatCompletionFunctionResponseObject",
    "CreateChatCompletionImageResponse",
    "CreateChatCompletionResponse",
    "CreateChatCompletionResponseChoicesItem",
    "CreateChatCompletionResponseChoicesItemFinishReason",
    "CreateChatCompletionResponseChoicesItemLogprobs",
    "CreateChatCompletionResponseObject",
    "CreateChatCompletionResponseServiceTier",
    "CreateChatCompletionStreamResponse",
    "CreateChatCompletionStreamResponseChoicesItem",
    "CreateChatCompletionStreamResponseChoicesItemFinishReason",
    "CreateChatCompletionStreamResponseChoicesItemLogprobs",
    "CreateChatCompletionStreamResponseObject",
    "CreateChatCompletionStreamResponseServiceTier",
    "CreateChatCompletionStreamResponseUsage",
    "CreateCompletionResponse",
    "CreateCompletionResponseChoicesItem",
    "CreateCompletionResponseChoicesItemFinishReason",
    "CreateCompletionResponseChoicesItemLogprobs",
    "CreateCompletionResponseObject",
    "CreateEmbeddingResponse",
    "CreateEmbeddingResponseObject",
    "CreateEmbeddingResponseUsage",
    "CreateMessageRequest",
    "CreateMessageRequestAttachmentsItem",
    "CreateMessageRequestAttachmentsItemToolsItem",
    "CreateMessageRequestAttachmentsItemToolsItem_CodeInterpreter",
    "CreateMessageRequestAttachmentsItemToolsItem_FileSearch",
    "CreateMessageRequestContent",
    "CreateMessageRequestContentOneItem",
    "CreateMessageRequestContentOneItem_ImageFile",
    "CreateMessageRequestContentOneItem_ImageUrl",
    "CreateMessageRequestContentOneItem_Text",
    "CreateMessageRequestRole",
    "CreateModerationResponse",
    "CreateModerationResponseResultsItem",
    "CreateModerationResponseResultsItemCategories",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypes",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesHarassmentItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesHarassmentThreateningItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesHateItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesHateThreateningItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesIllicitItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesIllicitViolentItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmInstructionsItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmIntentItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualMinorsItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceGraphicItem",
    "CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceItem",
    "CreateModerationResponseResultsItemCategoryScores",
    "CreateThreadRequest",
    "CreateThreadRequestToolResources",
    "CreateThreadRequestToolResourcesCodeInterpreter",
    "CreateThreadRequestToolResourcesFileSearch",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItem",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyAuto",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStatic",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStaticStatic",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Auto",
    "CreateThreadRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Static",
    "CreateTranscriptionResponseJson",
    "CreateTranscriptionResponseVerboseJson",
    "CreateTranslationResponseJson",
    "CreateTranslationResponseVerboseJson",
    "DefaultProjectErrorResponse",
    "DeleteAssistantResponse",
    "DeleteAssistantResponseObject",
    "DeleteFileResponse",
    "DeleteFileResponseObject",
    "DeleteMessageResponse",
    "DeleteMessageResponseObject",
    "DeleteModelResponse",
    "DeleteThreadResponse",
    "DeleteThreadResponseObject",
    "DeleteVectorStoreFileResponse",
    "DeleteVectorStoreFileResponseObject",
    "DeleteVectorStoreResponse",
    "DeleteVectorStoreResponseObject",
    "DoneEvent",
    "DoneEventData",
    "DoneEventEvent",
    "Embedding",
    "EmbeddingObject",
    "Error",
    "ErrorEvent",
    "ErrorEventEvent",
    "ErrorResponse",
    "FileSearchRankingOptions",
    "FileSearchRankingOptionsRanker",
    "FineTuneChatCompletionRequestAssistantMessage",
    "FineTuneChatRequestInput",
    "FineTuneChatRequestInputMessagesItem",
    "FineTuneCompletionRequestInput",
    "FineTuneDpoMethod",
    "FineTuneDpoMethodHyperparameters",
    "FineTuneDpoMethodHyperparametersBatchSize",
    "FineTuneDpoMethodHyperparametersBatchSizeZero",
    "FineTuneDpoMethodHyperparametersBeta",
    "FineTuneDpoMethodHyperparametersBetaZero",
    "FineTuneDpoMethodHyperparametersLearningRateMultiplier",
    "FineTuneDpoMethodHyperparametersLearningRateMultiplierZero",
    "FineTuneDpoMethodHyperparametersNEpochs",
    "FineTuneDpoMethodHyperparametersNEpochsZero",
    "FineTuneMethod",
    "FineTuneMethodType",
    "FineTunePreferenceRequestInput",
    "FineTunePreferenceRequestInputInput",
    "FineTunePreferenceRequestInputInputMessagesItem",
    "FineTuneSupervisedMethod",
    "FineTuneSupervisedMethodHyperparameters",
    "FineTuneSupervisedMethodHyperparametersBatchSize",
    "FineTuneSupervisedMethodHyperparametersBatchSizeZero",
    "FineTuneSupervisedMethodHyperparametersLearningRateMultiplier",
    "FineTuneSupervisedMethodHyperparametersLearningRateMultiplierZero",
    "FineTuneSupervisedMethodHyperparametersNEpochs",
    "FineTuneSupervisedMethodHyperparametersNEpochsZero",
    "FineTuningIntegration",
    "FineTuningIntegrationType",
    "FineTuningIntegrationWandb",
    "FineTuningJob",
    "FineTuningJobCheckpoint",
    "FineTuningJobCheckpointMetrics",
    "FineTuningJobCheckpointObject",
    "FineTuningJobError",
    "FineTuningJobEvent",
    "FineTuningJobEventLevel",
    "FineTuningJobEventObject",
    "FineTuningJobEventType",
    "FineTuningJobHyperparameters",
    "FineTuningJobHyperparametersBatchSize",
    "FineTuningJobHyperparametersBatchSizeZero",
    "FineTuningJobHyperparametersLearningRateMultiplier",
    "FineTuningJobHyperparametersLearningRateMultiplierZero",
    "FineTuningJobHyperparametersNEpochs",
    "FineTuningJobHyperparametersNEpochsZero",
    "FineTuningJobObject",
    "FineTuningJobStatus",
    "FunctionObject",
    "FunctionParameters",
    "Image",
    "ImagesResponse",
    "Invite",
    "InviteDeleteResponse",
    "InviteDeleteResponseObject",
    "InviteListResponse",
    "InviteListResponseObject",
    "InviteObject",
    "InviteProjectsItem",
    "InviteProjectsItemRole",
    "InviteRole",
    "InviteStatus",
    "ListAssistantsResponse",
    "ListAuditLogsRequestEffectiveAt",
    "ListAuditLogsResponse",
    "ListAuditLogsResponseObject",
    "ListBatchesResponse",
    "ListBatchesResponseObject",
    "ListFilesResponse",
    "ListFineTuningJobCheckpointsResponse",
    "ListFineTuningJobCheckpointsResponseObject",
    "ListFineTuningJobEventsResponse",
    "ListFineTuningJobEventsResponseObject",
    "ListMessagesResponse",
    "ListModelsResponse",
    "ListModelsResponseObject",
    "ListPaginatedFineTuningJobsResponse",
    "ListPaginatedFineTuningJobsResponseObject",
    "ListRunStepsResponse",
    "ListRunsResponse",
    "ListThreadsResponse",
    "ListVectorStoreFilesResponse",
    "ListVectorStoresResponse",
    "MessageContentImageFileObject",
    "MessageContentImageFileObjectImageFile",
    "MessageContentImageFileObjectImageFileDetail",
    "MessageContentImageUrlObject",
    "MessageContentImageUrlObjectImageUrl",
    "MessageContentImageUrlObjectImageUrlDetail",
    "MessageContentRefusalObject",
    "MessageContentTextAnnotationsFileCitationObject",
    "MessageContentTextAnnotationsFileCitationObjectFileCitation",
    "MessageContentTextAnnotationsFilePathObject",
    "MessageContentTextAnnotationsFilePathObjectFilePath",
    "MessageContentTextObject",
    "MessageContentTextObjectText",
    "MessageContentTextObjectTextAnnotationsItem",
    "MessageContentTextObjectTextAnnotationsItem_FileCitation",
    "MessageContentTextObjectTextAnnotationsItem_FilePath",
    "MessageDeltaContentImageFileObject",
    "MessageDeltaContentImageFileObjectImageFile",
    "MessageDeltaContentImageFileObjectImageFileDetail",
    "MessageDeltaContentImageUrlObject",
    "MessageDeltaContentImageUrlObjectImageUrl",
    "MessageDeltaContentImageUrlObjectImageUrlDetail",
    "MessageDeltaContentRefusalObject",
    "MessageDeltaContentTextAnnotationsFileCitationObject",
    "MessageDeltaContentTextAnnotationsFileCitationObjectFileCitation",
    "MessageDeltaContentTextAnnotationsFilePathObject",
    "MessageDeltaContentTextAnnotationsFilePathObjectFilePath",
    "MessageDeltaContentTextObject",
    "MessageDeltaContentTextObjectText",
    "MessageDeltaContentTextObjectTextAnnotationsItem",
    "MessageDeltaContentTextObjectTextAnnotationsItem_FileCitation",
    "MessageDeltaContentTextObjectTextAnnotationsItem_FilePath",
    "MessageDeltaObject",
    "MessageDeltaObjectDelta",
    "MessageDeltaObjectDeltaContentItem",
    "MessageDeltaObjectDeltaContentItem_ImageFile",
    "MessageDeltaObjectDeltaContentItem_ImageUrl",
    "MessageDeltaObjectDeltaContentItem_Refusal",
    "MessageDeltaObjectDeltaContentItem_Text",
    "MessageDeltaObjectDeltaRole",
    "MessageDeltaObjectObject",
    "MessageObject",
    "MessageObjectAttachmentsItem",
    "MessageObjectAttachmentsItemToolsItem",
    "MessageObjectAttachmentsItemToolsItem_CodeInterpreter",
    "MessageObjectAttachmentsItemToolsItem_FileSearch",
    "MessageObjectContentItem",
    "MessageObjectContentItem_ImageFile",
    "MessageObjectContentItem_ImageUrl",
    "MessageObjectContentItem_Refusal",
    "MessageObjectContentItem_Text",
    "MessageObjectIncompleteDetails",
    "MessageObjectIncompleteDetailsReason",
    "MessageObjectObject",
    "MessageObjectRole",
    "MessageObjectStatus",
    "MessageRequestContentTextObject",
    "MessageStreamEvent",
    "MessageStreamEventThreadMessageCompleted",
    "MessageStreamEventThreadMessageCreated",
    "MessageStreamEventThreadMessageDelta",
    "MessageStreamEventThreadMessageInProgress",
    "MessageStreamEventThreadMessageIncomplete",
    "MessageStreamEvent_ThreadMessageCompleted",
    "MessageStreamEvent_ThreadMessageCreated",
    "MessageStreamEvent_ThreadMessageDelta",
    "MessageStreamEvent_ThreadMessageInProgress",
    "MessageStreamEvent_ThreadMessageIncomplete",
    "Metadata",
    "Model",
    "ModelObject",
    "OpenAiFile",
    "OpenAiFileObject",
    "OpenAiFilePurpose",
    "OtherChunkingStrategyResponseParam",
    "ParallelToolCalls",
    "PredictionContent",
    "PredictionContentContent",
    "PredictionContentType",
    "Project",
    "ProjectApiKey",
    "ProjectApiKeyDeleteResponse",
    "ProjectApiKeyDeleteResponseObject",
    "ProjectApiKeyListResponse",
    "ProjectApiKeyListResponseObject",
    "ProjectApiKeyObject",
    "ProjectApiKeyOwner",
    "ProjectApiKeyOwnerType",
    "ProjectListResponse",
    "ProjectListResponseObject",
    "ProjectObject",
    "ProjectRateLimit",
    "ProjectRateLimitListResponse",
    "ProjectRateLimitListResponseObject",
    "ProjectRateLimitObject",
    "ProjectServiceAccount",
    "ProjectServiceAccountApiKey",
    "ProjectServiceAccountApiKeyObject",
    "ProjectServiceAccountCreateResponse",
    "ProjectServiceAccountCreateResponseObject",
    "ProjectServiceAccountCreateResponseRole",
    "ProjectServiceAccountDeleteResponse",
    "ProjectServiceAccountDeleteResponseObject",
    "ProjectServiceAccountListResponse",
    "ProjectServiceAccountListResponseObject",
    "ProjectServiceAccountObject",
    "ProjectServiceAccountRole",
    "ProjectStatus",
    "ProjectUser",
    "ProjectUserDeleteResponse",
    "ProjectUserDeleteResponseObject",
    "ProjectUserListResponse",
    "ProjectUserObject",
    "ProjectUserRole",
    "RealtimeClientEventConversationItemCreate",
    "RealtimeClientEventConversationItemCreateType",
    "RealtimeClientEventConversationItemDelete",
    "RealtimeClientEventConversationItemDeleteType",
    "RealtimeClientEventConversationItemTruncate",
    "RealtimeClientEventConversationItemTruncateType",
    "RealtimeClientEventInputAudioBufferAppend",
    "RealtimeClientEventInputAudioBufferAppendType",
    "RealtimeClientEventInputAudioBufferClear",
    "RealtimeClientEventInputAudioBufferClearType",
    "RealtimeClientEventInputAudioBufferCommit",
    "RealtimeClientEventInputAudioBufferCommitType",
    "RealtimeClientEventResponseCancel",
    "RealtimeClientEventResponseCancelType",
    "RealtimeClientEventResponseCreate",
    "RealtimeClientEventResponseCreateType",
    "RealtimeClientEventSessionUpdate",
    "RealtimeClientEventSessionUpdateType",
    "RealtimeConversationItem",
    "RealtimeConversationItemContentItem",
    "RealtimeConversationItemContentItemType",
    "RealtimeConversationItemObject",
    "RealtimeConversationItemRole",
    "RealtimeConversationItemStatus",
    "RealtimeConversationItemType",
    "RealtimeConversationItemWithReference",
    "RealtimeConversationItemWithReferenceContentItem",
    "RealtimeConversationItemWithReferenceContentItemType",
    "RealtimeConversationItemWithReferenceObject",
    "RealtimeConversationItemWithReferenceRole",
    "RealtimeConversationItemWithReferenceStatus",
    "RealtimeConversationItemWithReferenceType",
    "RealtimeResponse",
    "RealtimeResponseCreateParams",
    "RealtimeResponseCreateParamsConversation",
    "RealtimeResponseCreateParamsConversationOne",
    "RealtimeResponseCreateParamsMaxResponseOutputTokens",
    "RealtimeResponseCreateParamsMaxResponseOutputTokensOne",
    "RealtimeResponseCreateParamsModalitiesItem",
    "RealtimeResponseCreateParamsOutputAudioFormat",
    "RealtimeResponseCreateParamsToolsItem",
    "RealtimeResponseCreateParamsToolsItemType",
    "RealtimeResponseCreateParamsVoice",
    "RealtimeResponseMaxOutputTokens",
    "RealtimeResponseMaxOutputTokensOne",
    "RealtimeResponseModalitiesItem",
    "RealtimeResponseObject",
    "RealtimeResponseOutputAudioFormat",
    "RealtimeResponseStatus",
    "RealtimeResponseStatusDetails",
    "RealtimeResponseStatusDetailsError",
    "RealtimeResponseStatusDetailsReason",
    "RealtimeResponseStatusDetailsType",
    "RealtimeResponseUsage",
    "RealtimeResponseUsageInputTokenDetails",
    "RealtimeResponseUsageOutputTokenDetails",
    "RealtimeResponseVoice",
    "RealtimeServerEventConversationCreated",
    "RealtimeServerEventConversationCreatedConversation",
    "RealtimeServerEventConversationCreatedType",
    "RealtimeServerEventConversationItemCreated",
    "RealtimeServerEventConversationItemCreatedType",
    "RealtimeServerEventConversationItemDeleted",
    "RealtimeServerEventConversationItemDeletedType",
    "RealtimeServerEventConversationItemInputAudioTranscriptionCompleted",
    "RealtimeServerEventConversationItemInputAudioTranscriptionCompletedType",
    "RealtimeServerEventConversationItemInputAudioTranscriptionFailed",
    "RealtimeServerEventConversationItemInputAudioTranscriptionFailedError",
    "RealtimeServerEventConversationItemInputAudioTranscriptionFailedType",
    "RealtimeServerEventConversationItemTruncated",
    "RealtimeServerEventConversationItemTruncatedType",
    "RealtimeServerEventError",
    "RealtimeServerEventErrorError",
    "RealtimeServerEventErrorType",
    "RealtimeServerEventInputAudioBufferCleared",
    "RealtimeServerEventInputAudioBufferClearedType",
    "RealtimeServerEventInputAudioBufferCommitted",
    "RealtimeServerEventInputAudioBufferCommittedType",
    "RealtimeServerEventInputAudioBufferSpeechStarted",
    "RealtimeServerEventInputAudioBufferSpeechStartedType",
    "RealtimeServerEventInputAudioBufferSpeechStopped",
    "RealtimeServerEventInputAudioBufferSpeechStoppedType",
    "RealtimeServerEventRateLimitsUpdated",
    "RealtimeServerEventRateLimitsUpdatedRateLimitsItem",
    "RealtimeServerEventRateLimitsUpdatedRateLimitsItemName",
    "RealtimeServerEventRateLimitsUpdatedType",
    "RealtimeServerEventResponseAudioDelta",
    "RealtimeServerEventResponseAudioDeltaType",
    "RealtimeServerEventResponseAudioDone",
    "RealtimeServerEventResponseAudioDoneType",
    "RealtimeServerEventResponseAudioTranscriptDelta",
    "RealtimeServerEventResponseAudioTranscriptDeltaType",
    "RealtimeServerEventResponseAudioTranscriptDone",
    "RealtimeServerEventResponseAudioTranscriptDoneType",
    "RealtimeServerEventResponseContentPartAdded",
    "RealtimeServerEventResponseContentPartAddedPart",
    "RealtimeServerEventResponseContentPartAddedPartType",
    "RealtimeServerEventResponseContentPartAddedType",
    "RealtimeServerEventResponseContentPartDone",
    "RealtimeServerEventResponseContentPartDonePart",
    "RealtimeServerEventResponseContentPartDonePartType",
    "RealtimeServerEventResponseContentPartDoneType",
    "RealtimeServerEventResponseCreated",
    "RealtimeServerEventResponseCreatedType",
    "RealtimeServerEventResponseDone",
    "RealtimeServerEventResponseDoneType",
    "RealtimeServerEventResponseFunctionCallArgumentsDelta",
    "RealtimeServerEventResponseFunctionCallArgumentsDeltaType",
    "RealtimeServerEventResponseFunctionCallArgumentsDone",
    "RealtimeServerEventResponseFunctionCallArgumentsDoneType",
    "RealtimeServerEventResponseOutputItemAdded",
    "RealtimeServerEventResponseOutputItemAddedType",
    "RealtimeServerEventResponseOutputItemDone",
    "RealtimeServerEventResponseOutputItemDoneType",
    "RealtimeServerEventResponseTextDelta",
    "RealtimeServerEventResponseTextDeltaType",
    "RealtimeServerEventResponseTextDone",
    "RealtimeServerEventResponseTextDoneType",
    "RealtimeServerEventSessionCreated",
    "RealtimeServerEventSessionCreatedType",
    "RealtimeServerEventSessionUpdated",
    "RealtimeServerEventSessionUpdatedType",
    "RealtimeSession",
    "RealtimeSessionCreateRequest",
    "RealtimeSessionCreateRequestInputAudioFormat",
    "RealtimeSessionCreateRequestInputAudioTranscription",
    "RealtimeSessionCreateRequestMaxResponseOutputTokens",
    "RealtimeSessionCreateRequestMaxResponseOutputTokensOne",
    "RealtimeSessionCreateRequestModel",
    "RealtimeSessionCreateRequestOutputAudioFormat",
    "RealtimeSessionCreateRequestToolsItem",
    "RealtimeSessionCreateRequestToolsItemType",
    "RealtimeSessionCreateRequestTurnDetection",
    "RealtimeSessionCreateRequestVoice",
    "RealtimeSessionCreateResponse",
    "RealtimeSessionCreateResponseClientSecret",
    "RealtimeSessionCreateResponseInputAudioTranscription",
    "RealtimeSessionCreateResponseMaxResponseOutputTokens",
    "RealtimeSessionCreateResponseMaxResponseOutputTokensOne",
    "RealtimeSessionCreateResponseToolsItem",
    "RealtimeSessionCreateResponseToolsItemType",
    "RealtimeSessionCreateResponseTurnDetection",
    "RealtimeSessionCreateResponseVoice",
    "RealtimeSessionInputAudioFormat",
    "RealtimeSessionInputAudioTranscription",
    "RealtimeSessionMaxResponseOutputTokens",
    "RealtimeSessionMaxResponseOutputTokensOne",
    "RealtimeSessionModel",
    "RealtimeSessionModelOne",
    "RealtimeSessionOutputAudioFormat",
    "RealtimeSessionToolsItem",
    "RealtimeSessionToolsItemType",
    "RealtimeSessionTurnDetection",
    "RealtimeSessionTurnDetectionType",
    "RealtimeSessionVoice",
    "ReasoningEffort",
    "ResponseFormatJsonObject",
    "ResponseFormatJsonObjectType",
    "ResponseFormatJsonSchema",
    "ResponseFormatJsonSchemaJsonSchema",
    "ResponseFormatJsonSchemaSchema",
    "ResponseFormatJsonSchemaType",
    "ResponseFormatText",
    "ResponseFormatTextType",
    "RunCompletionUsage",
    "RunObject",
    "RunObjectIncompleteDetails",
    "RunObjectIncompleteDetailsReason",
    "RunObjectLastError",
    "RunObjectLastErrorCode",
    "RunObjectObject",
    "RunObjectRequiredAction",
    "RunObjectRequiredActionSubmitToolOutputs",
    "RunObjectRequiredActionType",
    "RunObjectResponseFormat",
    "RunObjectResponseFormatZero",
    "RunObjectStatus",
    "RunObjectToolChoice",
    "RunObjectToolChoiceZero",
    "RunObjectToolsItem",
    "RunObjectToolsItem_CodeInterpreter",
    "RunObjectToolsItem_FileSearch",
    "RunObjectToolsItem_Function",
    "RunObjectTruncationStrategy",
    "RunObjectTruncationStrategyType",
    "RunStepCompletionUsage",
    "RunStepDeltaObject",
    "RunStepDeltaObjectDelta",
    "RunStepDeltaObjectDeltaStepDetails",
    "RunStepDeltaObjectDeltaStepDetails_MessageCreation",
    "RunStepDeltaObjectDeltaStepDetails_ToolCalls",
    "RunStepDeltaObjectObject",
    "RunStepDeltaStepDetailsMessageCreationObject",
    "RunStepDeltaStepDetailsMessageCreationObjectMessageCreation",
    "RunStepDeltaStepDetailsToolCallsCodeObject",
    "RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreter",
    "RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem",
    "RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Image",
    "RunStepDeltaStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Logs",
    "RunStepDeltaStepDetailsToolCallsCodeOutputImageObject",
    "RunStepDeltaStepDetailsToolCallsCodeOutputImageObjectImage",
    "RunStepDeltaStepDetailsToolCallsCodeOutputLogsObject",
    "RunStepDeltaStepDetailsToolCallsFileSearchObject",
    "RunStepDeltaStepDetailsToolCallsFunctionObject",
    "RunStepDeltaStepDetailsToolCallsFunctionObjectFunction",
    "RunStepDeltaStepDetailsToolCallsObject",
    "RunStepDeltaStepDetailsToolCallsObjectToolCallsItem",
    "RunStepDeltaStepDetailsToolCallsObjectToolCallsItem_CodeInterpreter",
    "RunStepDeltaStepDetailsToolCallsObjectToolCallsItem_FileSearch",
    "RunStepDeltaStepDetailsToolCallsObjectToolCallsItem_Function",
    "RunStepDetailsMessageCreationObject",
    "RunStepDetailsMessageCreationObjectMessageCreation",
    "RunStepDetailsToolCallsCodeObject",
    "RunStepDetailsToolCallsCodeObjectCodeInterpreter",
    "RunStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem",
    "RunStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Image",
    "RunStepDetailsToolCallsCodeObjectCodeInterpreterOutputsItem_Logs",
    "RunStepDetailsToolCallsCodeOutputImageObject",
    "RunStepDetailsToolCallsCodeOutputImageObjectImage",
    "RunStepDetailsToolCallsCodeOutputLogsObject",
    "RunStepDetailsToolCallsFileSearchObject",
    "RunStepDetailsToolCallsFileSearchObjectFileSearch",
    "RunStepDetailsToolCallsFileSearchRankingOptionsObject",
    "RunStepDetailsToolCallsFileSearchRankingOptionsObjectRanker",
    "RunStepDetailsToolCallsFileSearchResultObject",
    "RunStepDetailsToolCallsFileSearchResultObjectContentItem",
    "RunStepDetailsToolCallsFileSearchResultObjectContentItemType",
    "RunStepDetailsToolCallsFunctionObject",
    "RunStepDetailsToolCallsFunctionObjectFunction",
    "RunStepDetailsToolCallsObject",
    "RunStepDetailsToolCallsObjectToolCallsItem",
    "RunStepDetailsToolCallsObjectToolCallsItem_CodeInterpreter",
    "RunStepDetailsToolCallsObjectToolCallsItem_FileSearch",
    "RunStepDetailsToolCallsObjectToolCallsItem_Function",
    "RunStepObject",
    "RunStepObjectLastError",
    "RunStepObjectLastErrorCode",
    "RunStepObjectObject",
    "RunStepObjectStatus",
    "RunStepObjectStepDetails",
    "RunStepObjectStepDetails_MessageCreation",
    "RunStepObjectStepDetails_ToolCalls",
    "RunStepObjectType",
    "RunStepStreamEvent",
    "RunStepStreamEventThreadRunStepCancelled",
    "RunStepStreamEventThreadRunStepCompleted",
    "RunStepStreamEventThreadRunStepCreated",
    "RunStepStreamEventThreadRunStepDelta",
    "RunStepStreamEventThreadRunStepExpired",
    "RunStepStreamEventThreadRunStepFailed",
    "RunStepStreamEventThreadRunStepInProgress",
    "RunStepStreamEvent_ThreadRunStepCancelled",
    "RunStepStreamEvent_ThreadRunStepCompleted",
    "RunStepStreamEvent_ThreadRunStepCreated",
    "RunStepStreamEvent_ThreadRunStepDelta",
    "RunStepStreamEvent_ThreadRunStepExpired",
    "RunStepStreamEvent_ThreadRunStepFailed",
    "RunStepStreamEvent_ThreadRunStepInProgress",
    "RunStreamEvent",
    "RunStreamEventThreadRunCancelled",
    "RunStreamEventThreadRunCancelling",
    "RunStreamEventThreadRunCompleted",
    "RunStreamEventThreadRunCreated",
    "RunStreamEventThreadRunExpired",
    "RunStreamEventThreadRunFailed",
    "RunStreamEventThreadRunInProgress",
    "RunStreamEventThreadRunIncomplete",
    "RunStreamEventThreadRunQueued",
    "RunStreamEventThreadRunRequiresAction",
    "RunStreamEvent_ThreadRunCancelled",
    "RunStreamEvent_ThreadRunCancelling",
    "RunStreamEvent_ThreadRunCompleted",
    "RunStreamEvent_ThreadRunCreated",
    "RunStreamEvent_ThreadRunExpired",
    "RunStreamEvent_ThreadRunFailed",
    "RunStreamEvent_ThreadRunInProgress",
    "RunStreamEvent_ThreadRunIncomplete",
    "RunStreamEvent_ThreadRunQueued",
    "RunStreamEvent_ThreadRunRequiresAction",
    "RunToolCallObject",
    "RunToolCallObjectFunction",
    "RunToolCallObjectType",
    "StaticChunkingStrategy",
    "StaticChunkingStrategyRequestParam",
    "StaticChunkingStrategyResponseParam",
    "ThreadObject",
    "ThreadObjectObject",
    "ThreadObjectToolResources",
    "ThreadObjectToolResourcesCodeInterpreter",
    "ThreadObjectToolResourcesFileSearch",
    "ThreadStreamEvent",
    "ThreadStreamEventEvent",
    "TranscriptionSegment",
    "TranscriptionWord",
    "TruncationObject",
    "TruncationObjectType",
    "Upload",
    "UploadFile",
    "UploadFileObject",
    "UploadFilePurpose",
    "UploadObject",
    "UploadPart",
    "UploadPartObject",
    "UploadStatus",
    "UsageAudioSpeechesResult",
    "UsageAudioTranscriptionsResult",
    "UsageCodeInterpreterSessionsResult",
    "UsageCompletionsResult",
    "UsageEmbeddingsResult",
    "UsageImagesResult",
    "UsageModerationsResult",
    "UsageResponse",
    "UsageResponseObject",
    "UsageTimeBucket",
    "UsageTimeBucketObject",
    "UsageTimeBucketResultItem",
    "UsageTimeBucketResultItem_OrganizationCostsResult",
    "UsageTimeBucketResultItem_OrganizationUsageAudioSpeechesResult",
    "UsageTimeBucketResultItem_OrganizationUsageAudioTranscriptionsResult",
    "UsageTimeBucketResultItem_OrganizationUsageCodeInterpreterSessionsResult",
    "UsageTimeBucketResultItem_OrganizationUsageCompletionsResult",
    "UsageTimeBucketResultItem_OrganizationUsageEmbeddingsResult",
    "UsageTimeBucketResultItem_OrganizationUsageImagesResult",
    "UsageTimeBucketResultItem_OrganizationUsageModerationsResult",
    "UsageTimeBucketResultItem_OrganizationUsageVectorStoresResult",
    "UsageVectorStoresResult",
    "User",
    "UserDeleteResponse",
    "UserDeleteResponseObject",
    "UserListResponse",
    "UserListResponseObject",
    "UserObject",
    "UserRole",
    "VectorStoreExpirationAfter",
    "VectorStoreExpirationAfterAnchor",
    "VectorStoreFileBatchObject",
    "VectorStoreFileBatchObjectFileCounts",
    "VectorStoreFileBatchObjectObject",
    "VectorStoreFileBatchObjectStatus",
    "VectorStoreFileObject",
    "VectorStoreFileObjectChunkingStrategy",
    "VectorStoreFileObjectChunkingStrategy_Other",
    "VectorStoreFileObjectChunkingStrategy_Static",
    "VectorStoreFileObjectLastError",
    "VectorStoreFileObjectLastErrorCode",
    "VectorStoreFileObjectObject",
    "VectorStoreFileObjectStatus",
    "VectorStoreObject",
    "VectorStoreObjectFileCounts",
    "VectorStoreObjectObject",
    "VectorStoreObjectStatus",
]
