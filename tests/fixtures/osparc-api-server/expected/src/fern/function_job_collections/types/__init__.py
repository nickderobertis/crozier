



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .function_job_collection_list_function_jobs_list_v0function_job_collections_function_job_collection_id_function_jobs_list_get_response_item import (
        FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem,
        FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_Project,
        FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_PythonCode,
        FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_Solver,
    )
    from .function_job_collection_list_function_jobs_v0function_job_collections_function_job_collection_id_function_jobs_get_response_item import (
        FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem,
        FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem_Project,
        FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem_PythonCode,
        FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem_Solver,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem": ".function_job_collection_list_function_jobs_list_v0function_job_collections_function_job_collection_id_function_jobs_list_get_response_item",
    "FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_Project": ".function_job_collection_list_function_jobs_list_v0function_job_collections_function_job_collection_id_function_jobs_list_get_response_item",
    "FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_PythonCode": ".function_job_collection_list_function_jobs_list_v0function_job_collections_function_job_collection_id_function_jobs_list_get_response_item",
    "FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_Solver": ".function_job_collection_list_function_jobs_list_v0function_job_collections_function_job_collection_id_function_jobs_list_get_response_item",
    "FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem": ".function_job_collection_list_function_jobs_v0function_job_collections_function_job_collection_id_function_jobs_get_response_item",
    "FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem_Project": ".function_job_collection_list_function_jobs_v0function_job_collections_function_job_collection_id_function_jobs_get_response_item",
    "FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem_PythonCode": ".function_job_collection_list_function_jobs_v0function_job_collections_function_job_collection_id_function_jobs_get_response_item",
    "FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem_Solver": ".function_job_collection_list_function_jobs_v0function_job_collections_function_job_collection_id_function_jobs_get_response_item",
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
    "FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem",
    "FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_Project",
    "FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_PythonCode",
    "FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_Solver",
    "FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem",
    "FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem_Project",
    "FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem_PythonCode",
    "FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem_Solver",
]
