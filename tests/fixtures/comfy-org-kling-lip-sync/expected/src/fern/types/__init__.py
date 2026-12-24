



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .kling_audio_upload_type import KlingAudioUploadType
    from .kling_lip_sync_input_object import KlingLipSyncInputObject
    from .kling_lip_sync_input_object_five import KlingLipSyncInputObjectFive
    from .kling_lip_sync_input_object_five_mode import KlingLipSyncInputObjectFiveMode
    from .kling_lip_sync_input_object_three import KlingLipSyncInputObjectThree
    from .kling_lip_sync_input_object_three_mode import KlingLipSyncInputObjectThreeMode
    from .kling_lip_sync_mode import KlingLipSyncMode
    from .kling_lip_sync_response import KlingLipSyncResponse
    from .kling_lip_sync_response_data import KlingLipSyncResponseData
    from .kling_lip_sync_response_data_task_info import KlingLipSyncResponseDataTaskInfo
    from .kling_lip_sync_response_data_task_result import KlingLipSyncResponseDataTaskResult
    from .kling_lip_sync_voice_language import KlingLipSyncVoiceLanguage
    from .kling_task_status import KlingTaskStatus
    from .kling_video_result import KlingVideoResult
_dynamic_imports: typing.Dict[str, str] = {
    "KlingAudioUploadType": ".kling_audio_upload_type",
    "KlingLipSyncInputObject": ".kling_lip_sync_input_object",
    "KlingLipSyncInputObjectFive": ".kling_lip_sync_input_object_five",
    "KlingLipSyncInputObjectFiveMode": ".kling_lip_sync_input_object_five_mode",
    "KlingLipSyncInputObjectThree": ".kling_lip_sync_input_object_three",
    "KlingLipSyncInputObjectThreeMode": ".kling_lip_sync_input_object_three_mode",
    "KlingLipSyncMode": ".kling_lip_sync_mode",
    "KlingLipSyncResponse": ".kling_lip_sync_response",
    "KlingLipSyncResponseData": ".kling_lip_sync_response_data",
    "KlingLipSyncResponseDataTaskInfo": ".kling_lip_sync_response_data_task_info",
    "KlingLipSyncResponseDataTaskResult": ".kling_lip_sync_response_data_task_result",
    "KlingLipSyncVoiceLanguage": ".kling_lip_sync_voice_language",
    "KlingTaskStatus": ".kling_task_status",
    "KlingVideoResult": ".kling_video_result",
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
    "KlingAudioUploadType",
    "KlingLipSyncInputObject",
    "KlingLipSyncInputObjectFive",
    "KlingLipSyncInputObjectFiveMode",
    "KlingLipSyncInputObjectThree",
    "KlingLipSyncInputObjectThreeMode",
    "KlingLipSyncMode",
    "KlingLipSyncResponse",
    "KlingLipSyncResponseData",
    "KlingLipSyncResponseDataTaskInfo",
    "KlingLipSyncResponseDataTaskResult",
    "KlingLipSyncVoiceLanguage",
    "KlingTaskStatus",
    "KlingVideoResult",
]
