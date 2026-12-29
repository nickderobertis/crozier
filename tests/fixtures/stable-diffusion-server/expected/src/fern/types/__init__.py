



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .aborted_event import AbortedEvent
    from .auth_token import AuthToken
    from .body_login_access_token_token_post import BodyLoginAccessTokenTokenPost
    from .create_task_task_post_request import (
        CreateTaskTaskPostRequest,
        CreateTaskTaskPostRequest_Img2Img,
        CreateTaskTaskPostRequest_Inpaint,
        CreateTaskTaskPostRequest_Txt2Img,
    )
    from .finished_event import FinishedEvent
    from .generated_blob import GeneratedBlob
    from .generated_blob_parameters_used import (
        GeneratedBlobParametersUsed,
        GeneratedBlobParametersUsed_Img2Img,
        GeneratedBlobParametersUsed_Inpaint,
        GeneratedBlobParametersUsed_Txt2Img,
    )
    from .get_endpoint_img2img_get_request_params_type import GetEndpointImg2ImgGetRequestParamsType
    from .get_endpoint_img2img_get_request_scheduler import GetEndpointImg2ImgGetRequestScheduler
    from .get_endpoint_inpaint_get_request_params_type import GetEndpointInpaintGetRequestParamsType
    from .get_endpoint_inpaint_get_request_scheduler import GetEndpointInpaintGetRequestScheduler
    from .get_endpoint_txt2img_get_request_params_type import GetEndpointTxt2ImgGetRequestParamsType
    from .get_endpoint_txt2img_get_request_scheduler import GetEndpointTxt2ImgGetRequestScheduler
    from .http_validation_error import HttpValidationError
    from .img2img_params import Img2ImgParams
    from .img2img_params_scheduler import Img2ImgParamsScheduler
    from .inpaint_params import InpaintParams
    from .inpaint_params_scheduler import InpaintParamsScheduler
    from .pending_event import PendingEvent
    from .poll_task_status_task_task_id_get_response import (
        PollTaskStatusTaskTaskIdGetResponse,
        PollTaskStatusTaskTaskIdGetResponse_Aborted,
        PollTaskStatusTaskTaskIdGetResponse_Finished,
        PollTaskStatusTaskTaskIdGetResponse_Pending,
        PollTaskStatusTaskTaskIdGetResponse_Started,
    )
    from .started_event import StartedEvent
    from .txt2img_params import Txt2ImgParams
    from .txt2img_params_scheduler import Txt2ImgParamsScheduler
    from .user_base import UserBase
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
_dynamic_imports: typing.Dict[str, str] = {
    "AbortedEvent": ".aborted_event",
    "AuthToken": ".auth_token",
    "BodyLoginAccessTokenTokenPost": ".body_login_access_token_token_post",
    "CreateTaskTaskPostRequest": ".create_task_task_post_request",
    "CreateTaskTaskPostRequest_Img2Img": ".create_task_task_post_request",
    "CreateTaskTaskPostRequest_Inpaint": ".create_task_task_post_request",
    "CreateTaskTaskPostRequest_Txt2Img": ".create_task_task_post_request",
    "FinishedEvent": ".finished_event",
    "GeneratedBlob": ".generated_blob",
    "GeneratedBlobParametersUsed": ".generated_blob_parameters_used",
    "GeneratedBlobParametersUsed_Img2Img": ".generated_blob_parameters_used",
    "GeneratedBlobParametersUsed_Inpaint": ".generated_blob_parameters_used",
    "GeneratedBlobParametersUsed_Txt2Img": ".generated_blob_parameters_used",
    "GetEndpointImg2ImgGetRequestParamsType": ".get_endpoint_img2img_get_request_params_type",
    "GetEndpointImg2ImgGetRequestScheduler": ".get_endpoint_img2img_get_request_scheduler",
    "GetEndpointInpaintGetRequestParamsType": ".get_endpoint_inpaint_get_request_params_type",
    "GetEndpointInpaintGetRequestScheduler": ".get_endpoint_inpaint_get_request_scheduler",
    "GetEndpointTxt2ImgGetRequestParamsType": ".get_endpoint_txt2img_get_request_params_type",
    "GetEndpointTxt2ImgGetRequestScheduler": ".get_endpoint_txt2img_get_request_scheduler",
    "HttpValidationError": ".http_validation_error",
    "Img2ImgParams": ".img2img_params",
    "Img2ImgParamsScheduler": ".img2img_params_scheduler",
    "InpaintParams": ".inpaint_params",
    "InpaintParamsScheduler": ".inpaint_params_scheduler",
    "PendingEvent": ".pending_event",
    "PollTaskStatusTaskTaskIdGetResponse": ".poll_task_status_task_task_id_get_response",
    "PollTaskStatusTaskTaskIdGetResponse_Aborted": ".poll_task_status_task_task_id_get_response",
    "PollTaskStatusTaskTaskIdGetResponse_Finished": ".poll_task_status_task_task_id_get_response",
    "PollTaskStatusTaskTaskIdGetResponse_Pending": ".poll_task_status_task_task_id_get_response",
    "PollTaskStatusTaskTaskIdGetResponse_Started": ".poll_task_status_task_task_id_get_response",
    "StartedEvent": ".started_event",
    "Txt2ImgParams": ".txt2img_params",
    "Txt2ImgParamsScheduler": ".txt2img_params_scheduler",
    "UserBase": ".user_base",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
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
    "AuthToken",
    "BodyLoginAccessTokenTokenPost",
    "CreateTaskTaskPostRequest",
    "CreateTaskTaskPostRequest_Img2Img",
    "CreateTaskTaskPostRequest_Inpaint",
    "CreateTaskTaskPostRequest_Txt2Img",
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
    "PendingEvent",
    "PollTaskStatusTaskTaskIdGetResponse",
    "PollTaskStatusTaskTaskIdGetResponse_Aborted",
    "PollTaskStatusTaskTaskIdGetResponse_Finished",
    "PollTaskStatusTaskTaskIdGetResponse_Pending",
    "PollTaskStatusTaskTaskIdGetResponse_Started",
    "StartedEvent",
    "Txt2ImgParams",
    "Txt2ImgParamsScheduler",
    "UserBase",
    "ValidationError",
    "ValidationErrorLocItem",
]
