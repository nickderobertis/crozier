



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_open_forms_id_submissions_submission_id_response import (
        DeleteOpenFormsIdSubmissionsSubmissionIdResponse,
    )
    from .get_open_forms_id_submissions_request_status import GetOpenFormsIdSubmissionsRequestStatus
    from .get_open_forms_id_submissions_response import GetOpenFormsIdSubmissionsResponse
    from .get_open_forms_id_submissions_response_links import GetOpenFormsIdSubmissionsResponseLinks
    from .get_open_forms_id_submissions_response_meta import GetOpenFormsIdSubmissionsResponseMeta
    from .post_forms_slug_answer_response import PostFormsSlugAnswerResponse
    from .post_open_forms_id_submissions_export_response import PostOpenFormsIdSubmissionsExportResponse
    from .post_open_forms_id_submissions_export_response_is_async import PostOpenFormsIdSubmissionsExportResponseIsAsync
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteOpenFormsIdSubmissionsSubmissionIdResponse": ".delete_open_forms_id_submissions_submission_id_response",
    "GetOpenFormsIdSubmissionsRequestStatus": ".get_open_forms_id_submissions_request_status",
    "GetOpenFormsIdSubmissionsResponse": ".get_open_forms_id_submissions_response",
    "GetOpenFormsIdSubmissionsResponseLinks": ".get_open_forms_id_submissions_response_links",
    "GetOpenFormsIdSubmissionsResponseMeta": ".get_open_forms_id_submissions_response_meta",
    "PostFormsSlugAnswerResponse": ".post_forms_slug_answer_response",
    "PostOpenFormsIdSubmissionsExportResponse": ".post_open_forms_id_submissions_export_response",
    "PostOpenFormsIdSubmissionsExportResponseIsAsync": ".post_open_forms_id_submissions_export_response_is_async",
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
    "DeleteOpenFormsIdSubmissionsSubmissionIdResponse",
    "GetOpenFormsIdSubmissionsRequestStatus",
    "GetOpenFormsIdSubmissionsResponse",
    "GetOpenFormsIdSubmissionsResponseLinks",
    "GetOpenFormsIdSubmissionsResponseMeta",
    "PostFormsSlugAnswerResponse",
    "PostOpenFormsIdSubmissionsExportResponse",
    "PostOpenFormsIdSubmissionsExportResponseIsAsync",
]
