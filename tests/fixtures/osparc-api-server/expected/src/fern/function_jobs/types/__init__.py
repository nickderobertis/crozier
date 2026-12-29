



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_function_job_v0function_jobs_function_job_id_get_response import (
        GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse,
        GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse_Project,
        GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse_PythonCode,
        GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse_Solver,
    )
    from .register_function_job_v0function_jobs_post_request import (
        RegisterFunctionJobV0FunctionJobsPostRequest,
        RegisterFunctionJobV0FunctionJobsPostRequest_Project,
        RegisterFunctionJobV0FunctionJobsPostRequest_PythonCode,
        RegisterFunctionJobV0FunctionJobsPostRequest_Solver,
    )
    from .register_function_job_v0function_jobs_post_response import (
        RegisterFunctionJobV0FunctionJobsPostResponse,
        RegisterFunctionJobV0FunctionJobsPostResponse_Project,
        RegisterFunctionJobV0FunctionJobsPostResponse_PythonCode,
        RegisterFunctionJobV0FunctionJobsPostResponse_Solver,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse": ".get_function_job_v0function_jobs_function_job_id_get_response",
    "GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse_Project": ".get_function_job_v0function_jobs_function_job_id_get_response",
    "GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse_PythonCode": ".get_function_job_v0function_jobs_function_job_id_get_response",
    "GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse_Solver": ".get_function_job_v0function_jobs_function_job_id_get_response",
    "RegisterFunctionJobV0FunctionJobsPostRequest": ".register_function_job_v0function_jobs_post_request",
    "RegisterFunctionJobV0FunctionJobsPostRequest_Project": ".register_function_job_v0function_jobs_post_request",
    "RegisterFunctionJobV0FunctionJobsPostRequest_PythonCode": ".register_function_job_v0function_jobs_post_request",
    "RegisterFunctionJobV0FunctionJobsPostRequest_Solver": ".register_function_job_v0function_jobs_post_request",
    "RegisterFunctionJobV0FunctionJobsPostResponse": ".register_function_job_v0function_jobs_post_response",
    "RegisterFunctionJobV0FunctionJobsPostResponse_Project": ".register_function_job_v0function_jobs_post_response",
    "RegisterFunctionJobV0FunctionJobsPostResponse_PythonCode": ".register_function_job_v0function_jobs_post_response",
    "RegisterFunctionJobV0FunctionJobsPostResponse_Solver": ".register_function_job_v0function_jobs_post_response",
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
    "GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse",
    "GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse_Project",
    "GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse_PythonCode",
    "GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse_Solver",
    "RegisterFunctionJobV0FunctionJobsPostRequest",
    "RegisterFunctionJobV0FunctionJobsPostRequest_Project",
    "RegisterFunctionJobV0FunctionJobsPostRequest_PythonCode",
    "RegisterFunctionJobV0FunctionJobsPostRequest_Solver",
    "RegisterFunctionJobV0FunctionJobsPostResponse",
    "RegisterFunctionJobV0FunctionJobsPostResponse_Project",
    "RegisterFunctionJobV0FunctionJobsPostResponse_PythonCode",
    "RegisterFunctionJobV0FunctionJobsPostResponse_Solver",
]
