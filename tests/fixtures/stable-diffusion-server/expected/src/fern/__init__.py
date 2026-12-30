



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AbortedEvent,
        AuthToken,
        BodyLoginAccessTokenTokenPost,
        CreateTaskTaskPostRequest,
        CreateTaskTaskPostRequest_Img2Img,
        CreateTaskTaskPostRequest_Inpaint,
        CreateTaskTaskPostRequest_Txt2Img,
        FinishedEvent,
        GeneratedBlob,
        GeneratedBlobParametersUsed,
        GeneratedBlobParametersUsed_Img2Img,
        GeneratedBlobParametersUsed_Inpaint,
        GeneratedBlobParametersUsed_Txt2Img,
        GetEndpointImg2ImgGetRequestParamsType,
        GetEndpointImg2ImgGetRequestScheduler,
        GetEndpointInpaintGetRequestParamsType,
        GetEndpointInpaintGetRequestScheduler,
        GetEndpointTxt2ImgGetRequestParamsType,
        GetEndpointTxt2ImgGetRequestScheduler,
        HttpValidationError,
        Img2ImgParams,
        Img2ImgParamsScheduler,
        InpaintParams,
        InpaintParamsScheduler,
        PendingEvent,
        PollTaskStatusTaskTaskIdGetResponse,
        PollTaskStatusTaskTaskIdGetResponse_Aborted,
        PollTaskStatusTaskTaskIdGetResponse_Finished,
        PollTaskStatusTaskTaskIdGetResponse_Pending,
        PollTaskStatusTaskTaskIdGetResponse_Started,
        StartedEvent,
        Txt2ImgParams,
        Txt2ImgParamsScheduler,
        UserBase,
        ValidationError,
        ValidationErrorLocItem,
    )
    from .errors import NotFoundError, UnprocessableEntityError
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AbortedEvent": ".types",
    "AsyncFernApi": ".client",
    "AuthToken": ".types",
    "BodyLoginAccessTokenTokenPost": ".types",
    "CreateTaskTaskPostRequest": ".types",
    "CreateTaskTaskPostRequest_Img2Img": ".types",
    "CreateTaskTaskPostRequest_Inpaint": ".types",
    "CreateTaskTaskPostRequest_Txt2Img": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FinishedEvent": ".types",
    "GeneratedBlob": ".types",
    "GeneratedBlobParametersUsed": ".types",
    "GeneratedBlobParametersUsed_Img2Img": ".types",
    "GeneratedBlobParametersUsed_Inpaint": ".types",
    "GeneratedBlobParametersUsed_Txt2Img": ".types",
    "GetEndpointImg2ImgGetRequestParamsType": ".types",
    "GetEndpointImg2ImgGetRequestScheduler": ".types",
    "GetEndpointInpaintGetRequestParamsType": ".types",
    "GetEndpointInpaintGetRequestScheduler": ".types",
    "GetEndpointTxt2ImgGetRequestParamsType": ".types",
    "GetEndpointTxt2ImgGetRequestScheduler": ".types",
    "HttpValidationError": ".types",
    "Img2ImgParams": ".types",
    "Img2ImgParamsScheduler": ".types",
    "InpaintParams": ".types",
    "InpaintParamsScheduler": ".types",
    "NotFoundError": ".errors",
    "PendingEvent": ".types",
    "PollTaskStatusTaskTaskIdGetResponse": ".types",
    "PollTaskStatusTaskTaskIdGetResponse_Aborted": ".types",
    "PollTaskStatusTaskTaskIdGetResponse_Finished": ".types",
    "PollTaskStatusTaskTaskIdGetResponse_Pending": ".types",
    "PollTaskStatusTaskTaskIdGetResponse_Started": ".types",
    "StartedEvent": ".types",
    "Txt2ImgParams": ".types",
    "Txt2ImgParamsScheduler": ".types",
    "UnprocessableEntityError": ".errors",
    "UserBase": ".types",
    "ValidationError": ".types",
    "ValidationErrorLocItem": ".types",
    "__version__": ".version",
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
    "AbortedEvent",
    "AsyncFernApi",
    "AuthToken",
    "BodyLoginAccessTokenTokenPost",
    "CreateTaskTaskPostRequest",
    "CreateTaskTaskPostRequest_Img2Img",
    "CreateTaskTaskPostRequest_Inpaint",
    "CreateTaskTaskPostRequest_Txt2Img",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FinishedEvent",
    "GeneratedBlob",
    "GeneratedBlobParametersUsed",
    "GeneratedBlobParametersUsed_Img2Img",
    "GeneratedBlobParametersUsed_Inpaint",
    "GeneratedBlobParametersUsed_Txt2Img",
    "GetEndpointImg2ImgGetRequestParamsType",
    "GetEndpointImg2ImgGetRequestScheduler",
    "GetEndpointInpaintGetRequestParamsType",
    "GetEndpointInpaintGetRequestScheduler",
    "GetEndpointTxt2ImgGetRequestParamsType",
    "GetEndpointTxt2ImgGetRequestScheduler",
    "HttpValidationError",
    "Img2ImgParams",
    "Img2ImgParamsScheduler",
    "InpaintParams",
    "InpaintParamsScheduler",
    "NotFoundError",
    "PendingEvent",
    "PollTaskStatusTaskTaskIdGetResponse",
    "PollTaskStatusTaskTaskIdGetResponse_Aborted",
    "PollTaskStatusTaskTaskIdGetResponse_Finished",
    "PollTaskStatusTaskTaskIdGetResponse_Pending",
    "PollTaskStatusTaskTaskIdGetResponse_Started",
    "StartedEvent",
    "Txt2ImgParams",
    "Txt2ImgParamsScheduler",
    "UnprocessableEntityError",
    "UserBase",
    "ValidationError",
    "ValidationErrorLocItem",
    "__version__",
]
