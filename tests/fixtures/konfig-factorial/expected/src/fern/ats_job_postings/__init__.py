



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        GetV1AtsJobPostingsRequestStatus,
        PostV1AtsJobPostingsRequestContractType,
        PostV1AtsJobPostingsRequestCoverLetterRequirement,
        PostV1AtsJobPostingsRequestCvRequirement,
        PostV1AtsJobPostingsRequestPhoneRequirement,
        PostV1AtsJobPostingsRequestPhotoRequirement,
        PostV1AtsJobPostingsRequestSalaryFormat,
        PostV1AtsJobPostingsRequestScheduleType,
        PostV1AtsJobPostingsRequestStatus,
        PutV1AtsJobPostingsIdRequestContractType,
        PutV1AtsJobPostingsIdRequestCoverLetterRequirement,
        PutV1AtsJobPostingsIdRequestCvRequirement,
        PutV1AtsJobPostingsIdRequestPhoneRequirement,
        PutV1AtsJobPostingsIdRequestPhotoRequirement,
        PutV1AtsJobPostingsIdRequestSalaryFormat,
        PutV1AtsJobPostingsIdRequestScheduleType,
        PutV1AtsJobPostingsIdRequestStatus,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetV1AtsJobPostingsRequestStatus": ".types",
    "PostV1AtsJobPostingsRequestContractType": ".types",
    "PostV1AtsJobPostingsRequestCoverLetterRequirement": ".types",
    "PostV1AtsJobPostingsRequestCvRequirement": ".types",
    "PostV1AtsJobPostingsRequestPhoneRequirement": ".types",
    "PostV1AtsJobPostingsRequestPhotoRequirement": ".types",
    "PostV1AtsJobPostingsRequestSalaryFormat": ".types",
    "PostV1AtsJobPostingsRequestScheduleType": ".types",
    "PostV1AtsJobPostingsRequestStatus": ".types",
    "PutV1AtsJobPostingsIdRequestContractType": ".types",
    "PutV1AtsJobPostingsIdRequestCoverLetterRequirement": ".types",
    "PutV1AtsJobPostingsIdRequestCvRequirement": ".types",
    "PutV1AtsJobPostingsIdRequestPhoneRequirement": ".types",
    "PutV1AtsJobPostingsIdRequestPhotoRequirement": ".types",
    "PutV1AtsJobPostingsIdRequestSalaryFormat": ".types",
    "PutV1AtsJobPostingsIdRequestScheduleType": ".types",
    "PutV1AtsJobPostingsIdRequestStatus": ".types",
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
    "GetV1AtsJobPostingsRequestStatus",
    "PostV1AtsJobPostingsRequestContractType",
    "PostV1AtsJobPostingsRequestCoverLetterRequirement",
    "PostV1AtsJobPostingsRequestCvRequirement",
    "PostV1AtsJobPostingsRequestPhoneRequirement",
    "PostV1AtsJobPostingsRequestPhotoRequirement",
    "PostV1AtsJobPostingsRequestSalaryFormat",
    "PostV1AtsJobPostingsRequestScheduleType",
    "PostV1AtsJobPostingsRequestStatus",
    "PutV1AtsJobPostingsIdRequestContractType",
    "PutV1AtsJobPostingsIdRequestCoverLetterRequirement",
    "PutV1AtsJobPostingsIdRequestCvRequirement",
    "PutV1AtsJobPostingsIdRequestPhoneRequirement",
    "PutV1AtsJobPostingsIdRequestPhotoRequirement",
    "PutV1AtsJobPostingsIdRequestSalaryFormat",
    "PutV1AtsJobPostingsIdRequestScheduleType",
    "PutV1AtsJobPostingsIdRequestStatus",
]
