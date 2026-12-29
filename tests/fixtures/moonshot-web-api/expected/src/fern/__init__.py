



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        BenchmarkCollectionType,
        BookmarkArguments,
        ChatRecord,
        CookbookResponseModel,
        DatasetResponseDto,
        EndpointDataModel,
        HttpValidationError,
        PromptInfo,
        PromptTemplate,
        RecipeResponseModel,
        RootModelListPromptTemplate,
        RootModelPromptInfo,
        SessionMetadataModel,
        SessionResponseModel,
        ValidationError,
        ValidationErrorLocItem,
    )
    from .errors import UnprocessableEntityError
    from . import (
        attack_modules,
        benchmark_results,
        benchmarking,
        bookmark,
        context_strategy,
        cookbook,
        datasets,
        endpoint,
        metric,
        prompt_template,
        recipe,
        red_teaming,
        runner,
    )
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .benchmark_results import DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse
    from .client import AsyncFernApi, FernApi
    from .endpoint import (
        AddNewEndpointApiV1LlmEndpointsPostResponse,
        DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse,
        UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse,
    )
    from .metric import DeleteMetricApiV1MetricsMetricIdDeleteResponse
    from .red_teaming import PromptApiV1SessionsRunnerIdPromptPostResponse
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AddNewEndpointApiV1LlmEndpointsPostResponse": ".endpoint",
    "AsyncFernApi": ".client",
    "BenchmarkCollectionType": ".types",
    "BookmarkArguments": ".types",
    "ChatRecord": ".types",
    "CookbookResponseModel": ".types",
    "DatasetResponseDto": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse": ".endpoint",
    "DeleteMetricApiV1MetricsMetricIdDeleteResponse": ".metric",
    "DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse": ".benchmark_results",
    "EndpointDataModel": ".types",
    "FernApi": ".client",
    "HttpValidationError": ".types",
    "PromptApiV1SessionsRunnerIdPromptPostResponse": ".red_teaming",
    "PromptInfo": ".types",
    "PromptTemplate": ".types",
    "RecipeResponseModel": ".types",
    "RootModelListPromptTemplate": ".types",
    "RootModelPromptInfo": ".types",
    "SessionMetadataModel": ".types",
    "SessionResponseModel": ".types",
    "UnprocessableEntityError": ".errors",
    "UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse": ".endpoint",
    "ValidationError": ".types",
    "ValidationErrorLocItem": ".types",
    "__version__": ".version",
    "attack_modules": ".attack_modules",
    "benchmark_results": ".benchmark_results",
    "benchmarking": ".benchmarking",
    "bookmark": ".bookmark",
    "context_strategy": ".context_strategy",
    "cookbook": ".cookbook",
    "datasets": ".datasets",
    "endpoint": ".endpoint",
    "metric": ".metric",
    "prompt_template": ".prompt_template",
    "recipe": ".recipe",
    "red_teaming": ".red_teaming",
    "runner": ".runner",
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
    "AddNewEndpointApiV1LlmEndpointsPostResponse",
    "AsyncFernApi",
    "BenchmarkCollectionType",
    "BookmarkArguments",
    "ChatRecord",
    "CookbookResponseModel",
    "DatasetResponseDto",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse",
    "DeleteMetricApiV1MetricsMetricIdDeleteResponse",
    "DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse",
    "EndpointDataModel",
    "FernApi",
    "HttpValidationError",
    "PromptApiV1SessionsRunnerIdPromptPostResponse",
    "PromptInfo",
    "PromptTemplate",
    "RecipeResponseModel",
    "RootModelListPromptTemplate",
    "RootModelPromptInfo",
    "SessionMetadataModel",
    "SessionResponseModel",
    "UnprocessableEntityError",
    "UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse",
    "ValidationError",
    "ValidationErrorLocItem",
    "__version__",
    "attack_modules",
    "benchmark_results",
    "benchmarking",
    "bookmark",
    "context_strategy",
    "cookbook",
    "datasets",
    "endpoint",
    "metric",
    "prompt_template",
    "recipe",
    "red_teaming",
    "runner",
]
