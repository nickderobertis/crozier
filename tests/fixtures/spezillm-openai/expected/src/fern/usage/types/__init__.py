



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .usage_audio_speeches_request_bucket_width import UsageAudioSpeechesRequestBucketWidth
    from .usage_audio_speeches_request_group_by_item import UsageAudioSpeechesRequestGroupByItem
    from .usage_audio_transcriptions_request_bucket_width import UsageAudioTranscriptionsRequestBucketWidth
    from .usage_audio_transcriptions_request_group_by_item import UsageAudioTranscriptionsRequestGroupByItem
    from .usage_code_interpreter_sessions_request_bucket_width import UsageCodeInterpreterSessionsRequestBucketWidth
    from .usage_code_interpreter_sessions_request_group_by_item import UsageCodeInterpreterSessionsRequestGroupByItem
    from .usage_completions_request_bucket_width import UsageCompletionsRequestBucketWidth
    from .usage_completions_request_group_by_item import UsageCompletionsRequestGroupByItem
    from .usage_costs_request_bucket_width import UsageCostsRequestBucketWidth
    from .usage_costs_request_group_by_item import UsageCostsRequestGroupByItem
    from .usage_embeddings_request_bucket_width import UsageEmbeddingsRequestBucketWidth
    from .usage_embeddings_request_group_by_item import UsageEmbeddingsRequestGroupByItem
    from .usage_images_request_bucket_width import UsageImagesRequestBucketWidth
    from .usage_images_request_group_by_item import UsageImagesRequestGroupByItem
    from .usage_images_request_sizes_item import UsageImagesRequestSizesItem
    from .usage_images_request_sources_item import UsageImagesRequestSourcesItem
    from .usage_moderations_request_bucket_width import UsageModerationsRequestBucketWidth
    from .usage_moderations_request_group_by_item import UsageModerationsRequestGroupByItem
    from .usage_vector_stores_request_bucket_width import UsageVectorStoresRequestBucketWidth
    from .usage_vector_stores_request_group_by_item import UsageVectorStoresRequestGroupByItem
_dynamic_imports: typing.Dict[str, str] = {
    "UsageAudioSpeechesRequestBucketWidth": ".usage_audio_speeches_request_bucket_width",
    "UsageAudioSpeechesRequestGroupByItem": ".usage_audio_speeches_request_group_by_item",
    "UsageAudioTranscriptionsRequestBucketWidth": ".usage_audio_transcriptions_request_bucket_width",
    "UsageAudioTranscriptionsRequestGroupByItem": ".usage_audio_transcriptions_request_group_by_item",
    "UsageCodeInterpreterSessionsRequestBucketWidth": ".usage_code_interpreter_sessions_request_bucket_width",
    "UsageCodeInterpreterSessionsRequestGroupByItem": ".usage_code_interpreter_sessions_request_group_by_item",
    "UsageCompletionsRequestBucketWidth": ".usage_completions_request_bucket_width",
    "UsageCompletionsRequestGroupByItem": ".usage_completions_request_group_by_item",
    "UsageCostsRequestBucketWidth": ".usage_costs_request_bucket_width",
    "UsageCostsRequestGroupByItem": ".usage_costs_request_group_by_item",
    "UsageEmbeddingsRequestBucketWidth": ".usage_embeddings_request_bucket_width",
    "UsageEmbeddingsRequestGroupByItem": ".usage_embeddings_request_group_by_item",
    "UsageImagesRequestBucketWidth": ".usage_images_request_bucket_width",
    "UsageImagesRequestGroupByItem": ".usage_images_request_group_by_item",
    "UsageImagesRequestSizesItem": ".usage_images_request_sizes_item",
    "UsageImagesRequestSourcesItem": ".usage_images_request_sources_item",
    "UsageModerationsRequestBucketWidth": ".usage_moderations_request_bucket_width",
    "UsageModerationsRequestGroupByItem": ".usage_moderations_request_group_by_item",
    "UsageVectorStoresRequestBucketWidth": ".usage_vector_stores_request_bucket_width",
    "UsageVectorStoresRequestGroupByItem": ".usage_vector_stores_request_group_by_item",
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
    "UsageAudioSpeechesRequestBucketWidth",
    "UsageAudioSpeechesRequestGroupByItem",
    "UsageAudioTranscriptionsRequestBucketWidth",
    "UsageAudioTranscriptionsRequestGroupByItem",
    "UsageCodeInterpreterSessionsRequestBucketWidth",
    "UsageCodeInterpreterSessionsRequestGroupByItem",
    "UsageCompletionsRequestBucketWidth",
    "UsageCompletionsRequestGroupByItem",
    "UsageCostsRequestBucketWidth",
    "UsageCostsRequestGroupByItem",
    "UsageEmbeddingsRequestBucketWidth",
    "UsageEmbeddingsRequestGroupByItem",
    "UsageImagesRequestBucketWidth",
    "UsageImagesRequestGroupByItem",
    "UsageImagesRequestSizesItem",
    "UsageImagesRequestSourcesItem",
    "UsageModerationsRequestBucketWidth",
    "UsageModerationsRequestGroupByItem",
    "UsageVectorStoresRequestBucketWidth",
    "UsageVectorStoresRequestGroupByItem",
]
