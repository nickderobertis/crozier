



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .apply_plan_response import ApplyPlanResponse
    from .create_plan_request import CreatePlanRequest
    from .create_plan_request_manifest_file_path import CreatePlanRequestManifestFilePath
    from .create_plan_request_manifest_file_path_deployed_from import CreatePlanRequestManifestFilePathDeployedFrom
    from .create_plan_request_manifest_file_path_deployed_from_source_organization_type import (
        CreatePlanRequestManifestFilePathDeployedFromSourceOrganizationType,
    )
    from .create_plan_request_manifest_file_path_source import CreatePlanRequestManifestFilePathSource
    from .create_plan_request_s3ref import CreatePlanRequestS3Ref
    from .create_plan_request_s3ref_deployed_from import CreatePlanRequestS3RefDeployedFrom
    from .create_plan_request_s3ref_deployed_from_source_organization_type import (
        CreatePlanRequestS3RefDeployedFromSourceOrganizationType,
    )
    from .create_plan_request_s3ref_s3ref import CreatePlanRequestS3RefS3Ref
    from .create_plan_request_s3ref_source import CreatePlanRequestS3RefSource
    from .create_plan_response import CreatePlanResponse
    from .upload_manifest_response import UploadManifestResponse
_dynamic_imports: typing.Dict[str, str] = {
    "ApplyPlanResponse": ".apply_plan_response",
    "CreatePlanRequest": ".create_plan_request",
    "CreatePlanRequestManifestFilePath": ".create_plan_request_manifest_file_path",
    "CreatePlanRequestManifestFilePathDeployedFrom": ".create_plan_request_manifest_file_path_deployed_from",
    "CreatePlanRequestManifestFilePathDeployedFromSourceOrganizationType": ".create_plan_request_manifest_file_path_deployed_from_source_organization_type",
    "CreatePlanRequestManifestFilePathSource": ".create_plan_request_manifest_file_path_source",
    "CreatePlanRequestS3Ref": ".create_plan_request_s3ref",
    "CreatePlanRequestS3RefDeployedFrom": ".create_plan_request_s3ref_deployed_from",
    "CreatePlanRequestS3RefDeployedFromSourceOrganizationType": ".create_plan_request_s3ref_deployed_from_source_organization_type",
    "CreatePlanRequestS3RefS3Ref": ".create_plan_request_s3ref_s3ref",
    "CreatePlanRequestS3RefSource": ".create_plan_request_s3ref_source",
    "CreatePlanResponse": ".create_plan_response",
    "UploadManifestResponse": ".upload_manifest_response",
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
    "ApplyPlanResponse",
    "CreatePlanRequest",
    "CreatePlanRequestManifestFilePath",
    "CreatePlanRequestManifestFilePathDeployedFrom",
    "CreatePlanRequestManifestFilePathDeployedFromSourceOrganizationType",
    "CreatePlanRequestManifestFilePathSource",
    "CreatePlanRequestS3Ref",
    "CreatePlanRequestS3RefDeployedFrom",
    "CreatePlanRequestS3RefDeployedFromSourceOrganizationType",
    "CreatePlanRequestS3RefS3Ref",
    "CreatePlanRequestS3RefSource",
    "CreatePlanResponse",
    "UploadManifestResponse",
]
