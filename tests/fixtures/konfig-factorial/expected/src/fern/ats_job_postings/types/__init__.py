



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_v1ats_job_postings_request_status import GetV1AtsJobPostingsRequestStatus
    from .post_v1ats_job_postings_request_contract_type import PostV1AtsJobPostingsRequestContractType
    from .post_v1ats_job_postings_request_cover_letter_requirement import (
        PostV1AtsJobPostingsRequestCoverLetterRequirement,
    )
    from .post_v1ats_job_postings_request_cv_requirement import PostV1AtsJobPostingsRequestCvRequirement
    from .post_v1ats_job_postings_request_phone_requirement import PostV1AtsJobPostingsRequestPhoneRequirement
    from .post_v1ats_job_postings_request_photo_requirement import PostV1AtsJobPostingsRequestPhotoRequirement
    from .post_v1ats_job_postings_request_salary_format import PostV1AtsJobPostingsRequestSalaryFormat
    from .post_v1ats_job_postings_request_schedule_type import PostV1AtsJobPostingsRequestScheduleType
    from .post_v1ats_job_postings_request_status import PostV1AtsJobPostingsRequestStatus
    from .put_v1ats_job_postings_id_request_contract_type import PutV1AtsJobPostingsIdRequestContractType
    from .put_v1ats_job_postings_id_request_cover_letter_requirement import (
        PutV1AtsJobPostingsIdRequestCoverLetterRequirement,
    )
    from .put_v1ats_job_postings_id_request_cv_requirement import PutV1AtsJobPostingsIdRequestCvRequirement
    from .put_v1ats_job_postings_id_request_phone_requirement import PutV1AtsJobPostingsIdRequestPhoneRequirement
    from .put_v1ats_job_postings_id_request_photo_requirement import PutV1AtsJobPostingsIdRequestPhotoRequirement
    from .put_v1ats_job_postings_id_request_salary_format import PutV1AtsJobPostingsIdRequestSalaryFormat
    from .put_v1ats_job_postings_id_request_schedule_type import PutV1AtsJobPostingsIdRequestScheduleType
    from .put_v1ats_job_postings_id_request_status import PutV1AtsJobPostingsIdRequestStatus
_dynamic_imports: typing.Dict[str, str] = {
    "GetV1AtsJobPostingsRequestStatus": ".get_v1ats_job_postings_request_status",
    "PostV1AtsJobPostingsRequestContractType": ".post_v1ats_job_postings_request_contract_type",
    "PostV1AtsJobPostingsRequestCoverLetterRequirement": ".post_v1ats_job_postings_request_cover_letter_requirement",
    "PostV1AtsJobPostingsRequestCvRequirement": ".post_v1ats_job_postings_request_cv_requirement",
    "PostV1AtsJobPostingsRequestPhoneRequirement": ".post_v1ats_job_postings_request_phone_requirement",
    "PostV1AtsJobPostingsRequestPhotoRequirement": ".post_v1ats_job_postings_request_photo_requirement",
    "PostV1AtsJobPostingsRequestSalaryFormat": ".post_v1ats_job_postings_request_salary_format",
    "PostV1AtsJobPostingsRequestScheduleType": ".post_v1ats_job_postings_request_schedule_type",
    "PostV1AtsJobPostingsRequestStatus": ".post_v1ats_job_postings_request_status",
    "PutV1AtsJobPostingsIdRequestContractType": ".put_v1ats_job_postings_id_request_contract_type",
    "PutV1AtsJobPostingsIdRequestCoverLetterRequirement": ".put_v1ats_job_postings_id_request_cover_letter_requirement",
    "PutV1AtsJobPostingsIdRequestCvRequirement": ".put_v1ats_job_postings_id_request_cv_requirement",
    "PutV1AtsJobPostingsIdRequestPhoneRequirement": ".put_v1ats_job_postings_id_request_phone_requirement",
    "PutV1AtsJobPostingsIdRequestPhotoRequirement": ".put_v1ats_job_postings_id_request_photo_requirement",
    "PutV1AtsJobPostingsIdRequestSalaryFormat": ".put_v1ats_job_postings_id_request_salary_format",
    "PutV1AtsJobPostingsIdRequestScheduleType": ".put_v1ats_job_postings_id_request_schedule_type",
    "PutV1AtsJobPostingsIdRequestStatus": ".put_v1ats_job_postings_id_request_status",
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
