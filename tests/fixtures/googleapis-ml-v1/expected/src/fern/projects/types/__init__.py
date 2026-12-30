



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .ml_projects_explain_request_alt import MlProjectsExplainRequestAlt
    from .ml_projects_explain_request_xgafv import MlProjectsExplainRequestXgafv
    from .ml_projects_get_config_request_alt import MlProjectsGetConfigRequestAlt
    from .ml_projects_get_config_request_xgafv import MlProjectsGetConfigRequestXgafv
    from .ml_projects_jobs_create_request_alt import MlProjectsJobsCreateRequestAlt
    from .ml_projects_jobs_create_request_xgafv import MlProjectsJobsCreateRequestXgafv
    from .ml_projects_jobs_list_request_alt import MlProjectsJobsListRequestAlt
    from .ml_projects_jobs_list_request_xgafv import MlProjectsJobsListRequestXgafv
    from .ml_projects_locations_list_request_alt import MlProjectsLocationsListRequestAlt
    from .ml_projects_locations_list_request_xgafv import MlProjectsLocationsListRequestXgafv
    from .ml_projects_locations_studies_create_request_alt import MlProjectsLocationsStudiesCreateRequestAlt
    from .ml_projects_locations_studies_create_request_xgafv import MlProjectsLocationsStudiesCreateRequestXgafv
    from .ml_projects_locations_studies_list_request_alt import MlProjectsLocationsStudiesListRequestAlt
    from .ml_projects_locations_studies_list_request_xgafv import MlProjectsLocationsStudiesListRequestXgafv
    from .ml_projects_locations_studies_trials_add_measurement_request_alt import (
        MlProjectsLocationsStudiesTrialsAddMeasurementRequestAlt,
    )
    from .ml_projects_locations_studies_trials_add_measurement_request_xgafv import (
        MlProjectsLocationsStudiesTrialsAddMeasurementRequestXgafv,
    )
    from .ml_projects_locations_studies_trials_check_early_stopping_state_request_alt import (
        MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestAlt,
    )
    from .ml_projects_locations_studies_trials_check_early_stopping_state_request_xgafv import (
        MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestXgafv,
    )
    from .ml_projects_locations_studies_trials_complete_request_alt import (
        MlProjectsLocationsStudiesTrialsCompleteRequestAlt,
    )
    from .ml_projects_locations_studies_trials_complete_request_xgafv import (
        MlProjectsLocationsStudiesTrialsCompleteRequestXgafv,
    )
    from .ml_projects_locations_studies_trials_create_request_alt import (
        MlProjectsLocationsStudiesTrialsCreateRequestAlt,
    )
    from .ml_projects_locations_studies_trials_create_request_xgafv import (
        MlProjectsLocationsStudiesTrialsCreateRequestXgafv,
    )
    from .ml_projects_locations_studies_trials_list_optimal_trials_request_alt import (
        MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestAlt,
    )
    from .ml_projects_locations_studies_trials_list_optimal_trials_request_xgafv import (
        MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestXgafv,
    )
    from .ml_projects_locations_studies_trials_list_request_alt import MlProjectsLocationsStudiesTrialsListRequestAlt
    from .ml_projects_locations_studies_trials_list_request_xgafv import (
        MlProjectsLocationsStudiesTrialsListRequestXgafv,
    )
    from .ml_projects_locations_studies_trials_stop_request_alt import MlProjectsLocationsStudiesTrialsStopRequestAlt
    from .ml_projects_locations_studies_trials_stop_request_xgafv import (
        MlProjectsLocationsStudiesTrialsStopRequestXgafv,
    )
    from .ml_projects_locations_studies_trials_suggest_request_alt import (
        MlProjectsLocationsStudiesTrialsSuggestRequestAlt,
    )
    from .ml_projects_locations_studies_trials_suggest_request_xgafv import (
        MlProjectsLocationsStudiesTrialsSuggestRequestXgafv,
    )
    from .ml_projects_models_create_request_alt import MlProjectsModelsCreateRequestAlt
    from .ml_projects_models_create_request_xgafv import MlProjectsModelsCreateRequestXgafv
    from .ml_projects_models_get_iam_policy_request_alt import MlProjectsModelsGetIamPolicyRequestAlt
    from .ml_projects_models_get_iam_policy_request_xgafv import MlProjectsModelsGetIamPolicyRequestXgafv
    from .ml_projects_models_list_request_alt import MlProjectsModelsListRequestAlt
    from .ml_projects_models_list_request_xgafv import MlProjectsModelsListRequestXgafv
    from .ml_projects_models_set_iam_policy_request_alt import MlProjectsModelsSetIamPolicyRequestAlt
    from .ml_projects_models_set_iam_policy_request_xgafv import MlProjectsModelsSetIamPolicyRequestXgafv
    from .ml_projects_models_test_iam_permissions_request_alt import MlProjectsModelsTestIamPermissionsRequestAlt
    from .ml_projects_models_test_iam_permissions_request_xgafv import MlProjectsModelsTestIamPermissionsRequestXgafv
    from .ml_projects_models_versions_create_request_alt import MlProjectsModelsVersionsCreateRequestAlt
    from .ml_projects_models_versions_create_request_xgafv import MlProjectsModelsVersionsCreateRequestXgafv
    from .ml_projects_models_versions_delete_request_alt import MlProjectsModelsVersionsDeleteRequestAlt
    from .ml_projects_models_versions_delete_request_xgafv import MlProjectsModelsVersionsDeleteRequestXgafv
    from .ml_projects_models_versions_list_request_alt import MlProjectsModelsVersionsListRequestAlt
    from .ml_projects_models_versions_list_request_xgafv import MlProjectsModelsVersionsListRequestXgafv
    from .ml_projects_models_versions_patch_request_alt import MlProjectsModelsVersionsPatchRequestAlt
    from .ml_projects_models_versions_patch_request_xgafv import MlProjectsModelsVersionsPatchRequestXgafv
    from .ml_projects_models_versions_set_default_request_alt import MlProjectsModelsVersionsSetDefaultRequestAlt
    from .ml_projects_models_versions_set_default_request_xgafv import MlProjectsModelsVersionsSetDefaultRequestXgafv
    from .ml_projects_operations_cancel_request_alt import MlProjectsOperationsCancelRequestAlt
    from .ml_projects_operations_cancel_request_xgafv import MlProjectsOperationsCancelRequestXgafv
    from .ml_projects_operations_get_request_alt import MlProjectsOperationsGetRequestAlt
    from .ml_projects_operations_get_request_xgafv import MlProjectsOperationsGetRequestXgafv
    from .ml_projects_operations_list_request_alt import MlProjectsOperationsListRequestAlt
    from .ml_projects_operations_list_request_xgafv import MlProjectsOperationsListRequestXgafv
    from .ml_projects_predict_request_alt import MlProjectsPredictRequestAlt
    from .ml_projects_predict_request_xgafv import MlProjectsPredictRequestXgafv
_dynamic_imports: typing.Dict[str, str] = {
    "MlProjectsExplainRequestAlt": ".ml_projects_explain_request_alt",
    "MlProjectsExplainRequestXgafv": ".ml_projects_explain_request_xgafv",
    "MlProjectsGetConfigRequestAlt": ".ml_projects_get_config_request_alt",
    "MlProjectsGetConfigRequestXgafv": ".ml_projects_get_config_request_xgafv",
    "MlProjectsJobsCreateRequestAlt": ".ml_projects_jobs_create_request_alt",
    "MlProjectsJobsCreateRequestXgafv": ".ml_projects_jobs_create_request_xgafv",
    "MlProjectsJobsListRequestAlt": ".ml_projects_jobs_list_request_alt",
    "MlProjectsJobsListRequestXgafv": ".ml_projects_jobs_list_request_xgafv",
    "MlProjectsLocationsListRequestAlt": ".ml_projects_locations_list_request_alt",
    "MlProjectsLocationsListRequestXgafv": ".ml_projects_locations_list_request_xgafv",
    "MlProjectsLocationsStudiesCreateRequestAlt": ".ml_projects_locations_studies_create_request_alt",
    "MlProjectsLocationsStudiesCreateRequestXgafv": ".ml_projects_locations_studies_create_request_xgafv",
    "MlProjectsLocationsStudiesListRequestAlt": ".ml_projects_locations_studies_list_request_alt",
    "MlProjectsLocationsStudiesListRequestXgafv": ".ml_projects_locations_studies_list_request_xgafv",
    "MlProjectsLocationsStudiesTrialsAddMeasurementRequestAlt": ".ml_projects_locations_studies_trials_add_measurement_request_alt",
    "MlProjectsLocationsStudiesTrialsAddMeasurementRequestXgafv": ".ml_projects_locations_studies_trials_add_measurement_request_xgafv",
    "MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestAlt": ".ml_projects_locations_studies_trials_check_early_stopping_state_request_alt",
    "MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestXgafv": ".ml_projects_locations_studies_trials_check_early_stopping_state_request_xgafv",
    "MlProjectsLocationsStudiesTrialsCompleteRequestAlt": ".ml_projects_locations_studies_trials_complete_request_alt",
    "MlProjectsLocationsStudiesTrialsCompleteRequestXgafv": ".ml_projects_locations_studies_trials_complete_request_xgafv",
    "MlProjectsLocationsStudiesTrialsCreateRequestAlt": ".ml_projects_locations_studies_trials_create_request_alt",
    "MlProjectsLocationsStudiesTrialsCreateRequestXgafv": ".ml_projects_locations_studies_trials_create_request_xgafv",
    "MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestAlt": ".ml_projects_locations_studies_trials_list_optimal_trials_request_alt",
    "MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestXgafv": ".ml_projects_locations_studies_trials_list_optimal_trials_request_xgafv",
    "MlProjectsLocationsStudiesTrialsListRequestAlt": ".ml_projects_locations_studies_trials_list_request_alt",
    "MlProjectsLocationsStudiesTrialsListRequestXgafv": ".ml_projects_locations_studies_trials_list_request_xgafv",
    "MlProjectsLocationsStudiesTrialsStopRequestAlt": ".ml_projects_locations_studies_trials_stop_request_alt",
    "MlProjectsLocationsStudiesTrialsStopRequestXgafv": ".ml_projects_locations_studies_trials_stop_request_xgafv",
    "MlProjectsLocationsStudiesTrialsSuggestRequestAlt": ".ml_projects_locations_studies_trials_suggest_request_alt",
    "MlProjectsLocationsStudiesTrialsSuggestRequestXgafv": ".ml_projects_locations_studies_trials_suggest_request_xgafv",
    "MlProjectsModelsCreateRequestAlt": ".ml_projects_models_create_request_alt",
    "MlProjectsModelsCreateRequestXgafv": ".ml_projects_models_create_request_xgafv",
    "MlProjectsModelsGetIamPolicyRequestAlt": ".ml_projects_models_get_iam_policy_request_alt",
    "MlProjectsModelsGetIamPolicyRequestXgafv": ".ml_projects_models_get_iam_policy_request_xgafv",
    "MlProjectsModelsListRequestAlt": ".ml_projects_models_list_request_alt",
    "MlProjectsModelsListRequestXgafv": ".ml_projects_models_list_request_xgafv",
    "MlProjectsModelsSetIamPolicyRequestAlt": ".ml_projects_models_set_iam_policy_request_alt",
    "MlProjectsModelsSetIamPolicyRequestXgafv": ".ml_projects_models_set_iam_policy_request_xgafv",
    "MlProjectsModelsTestIamPermissionsRequestAlt": ".ml_projects_models_test_iam_permissions_request_alt",
    "MlProjectsModelsTestIamPermissionsRequestXgafv": ".ml_projects_models_test_iam_permissions_request_xgafv",
    "MlProjectsModelsVersionsCreateRequestAlt": ".ml_projects_models_versions_create_request_alt",
    "MlProjectsModelsVersionsCreateRequestXgafv": ".ml_projects_models_versions_create_request_xgafv",
    "MlProjectsModelsVersionsDeleteRequestAlt": ".ml_projects_models_versions_delete_request_alt",
    "MlProjectsModelsVersionsDeleteRequestXgafv": ".ml_projects_models_versions_delete_request_xgafv",
    "MlProjectsModelsVersionsListRequestAlt": ".ml_projects_models_versions_list_request_alt",
    "MlProjectsModelsVersionsListRequestXgafv": ".ml_projects_models_versions_list_request_xgafv",
    "MlProjectsModelsVersionsPatchRequestAlt": ".ml_projects_models_versions_patch_request_alt",
    "MlProjectsModelsVersionsPatchRequestXgafv": ".ml_projects_models_versions_patch_request_xgafv",
    "MlProjectsModelsVersionsSetDefaultRequestAlt": ".ml_projects_models_versions_set_default_request_alt",
    "MlProjectsModelsVersionsSetDefaultRequestXgafv": ".ml_projects_models_versions_set_default_request_xgafv",
    "MlProjectsOperationsCancelRequestAlt": ".ml_projects_operations_cancel_request_alt",
    "MlProjectsOperationsCancelRequestXgafv": ".ml_projects_operations_cancel_request_xgafv",
    "MlProjectsOperationsGetRequestAlt": ".ml_projects_operations_get_request_alt",
    "MlProjectsOperationsGetRequestXgafv": ".ml_projects_operations_get_request_xgafv",
    "MlProjectsOperationsListRequestAlt": ".ml_projects_operations_list_request_alt",
    "MlProjectsOperationsListRequestXgafv": ".ml_projects_operations_list_request_xgafv",
    "MlProjectsPredictRequestAlt": ".ml_projects_predict_request_alt",
    "MlProjectsPredictRequestXgafv": ".ml_projects_predict_request_xgafv",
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
    "MlProjectsExplainRequestAlt",
    "MlProjectsExplainRequestXgafv",
    "MlProjectsGetConfigRequestAlt",
    "MlProjectsGetConfigRequestXgafv",
    "MlProjectsJobsCreateRequestAlt",
    "MlProjectsJobsCreateRequestXgafv",
    "MlProjectsJobsListRequestAlt",
    "MlProjectsJobsListRequestXgafv",
    "MlProjectsLocationsListRequestAlt",
    "MlProjectsLocationsListRequestXgafv",
    "MlProjectsLocationsStudiesCreateRequestAlt",
    "MlProjectsLocationsStudiesCreateRequestXgafv",
    "MlProjectsLocationsStudiesListRequestAlt",
    "MlProjectsLocationsStudiesListRequestXgafv",
    "MlProjectsLocationsStudiesTrialsAddMeasurementRequestAlt",
    "MlProjectsLocationsStudiesTrialsAddMeasurementRequestXgafv",
    "MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestAlt",
    "MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestXgafv",
    "MlProjectsLocationsStudiesTrialsCompleteRequestAlt",
    "MlProjectsLocationsStudiesTrialsCompleteRequestXgafv",
    "MlProjectsLocationsStudiesTrialsCreateRequestAlt",
    "MlProjectsLocationsStudiesTrialsCreateRequestXgafv",
    "MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestAlt",
    "MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestXgafv",
    "MlProjectsLocationsStudiesTrialsListRequestAlt",
    "MlProjectsLocationsStudiesTrialsListRequestXgafv",
    "MlProjectsLocationsStudiesTrialsStopRequestAlt",
    "MlProjectsLocationsStudiesTrialsStopRequestXgafv",
    "MlProjectsLocationsStudiesTrialsSuggestRequestAlt",
    "MlProjectsLocationsStudiesTrialsSuggestRequestXgafv",
    "MlProjectsModelsCreateRequestAlt",
    "MlProjectsModelsCreateRequestXgafv",
    "MlProjectsModelsGetIamPolicyRequestAlt",
    "MlProjectsModelsGetIamPolicyRequestXgafv",
    "MlProjectsModelsListRequestAlt",
    "MlProjectsModelsListRequestXgafv",
    "MlProjectsModelsSetIamPolicyRequestAlt",
    "MlProjectsModelsSetIamPolicyRequestXgafv",
    "MlProjectsModelsTestIamPermissionsRequestAlt",
    "MlProjectsModelsTestIamPermissionsRequestXgafv",
    "MlProjectsModelsVersionsCreateRequestAlt",
    "MlProjectsModelsVersionsCreateRequestXgafv",
    "MlProjectsModelsVersionsDeleteRequestAlt",
    "MlProjectsModelsVersionsDeleteRequestXgafv",
    "MlProjectsModelsVersionsListRequestAlt",
    "MlProjectsModelsVersionsListRequestXgafv",
    "MlProjectsModelsVersionsPatchRequestAlt",
    "MlProjectsModelsVersionsPatchRequestXgafv",
    "MlProjectsModelsVersionsSetDefaultRequestAlt",
    "MlProjectsModelsVersionsSetDefaultRequestXgafv",
    "MlProjectsOperationsCancelRequestAlt",
    "MlProjectsOperationsCancelRequestXgafv",
    "MlProjectsOperationsGetRequestAlt",
    "MlProjectsOperationsGetRequestXgafv",
    "MlProjectsOperationsListRequestAlt",
    "MlProjectsOperationsListRequestXgafv",
    "MlProjectsPredictRequestAlt",
    "MlProjectsPredictRequestXgafv",
]
