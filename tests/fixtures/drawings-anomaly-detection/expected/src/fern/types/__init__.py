



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .age_group_model_response import AgeGroupModelResponse
    from .age_grouping_strategy import AgeGroupingStrategy
    from .analysis_history_response import AnalysisHistoryResponse
    from .analysis_method import AnalysisMethod
    from .analysis_result_response import AnalysisResultResponse
    from .anomaly_analysis_response import AnomalyAnalysisResponse
    from .batch_analysis_response import BatchAnalysisResponse
    from .comparison_example_response import ComparisonExampleResponse
    from .configuration_update_request import ConfigurationUpdateRequest
    from .drawing_list_response import DrawingListResponse
    from .drawing_response import DrawingResponse
    from .expert_label import ExpertLabel
    from .health_check_response import HealthCheckResponse
    from .http_validation_error import HttpValidationError
    from .interpretability_response import InterpretabilityResponse
    from .model_list_response import ModelListResponse
    from .model_status import ModelStatus
    from .model_status_response import ModelStatusResponse
    from .success_response import SuccessResponse
    from .system_configuration_response import SystemConfigurationResponse
    from .threshold_update_request import ThresholdUpdateRequest
    from .training_environment import TrainingEnvironment
    from .training_job_response import TrainingJobResponse
    from .training_report_response import TrainingReportResponse
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .vision_model import VisionModel
_dynamic_imports: typing.Dict[str, str] = {
    "AgeGroupModelResponse": ".age_group_model_response",
    "AgeGroupingStrategy": ".age_grouping_strategy",
    "AnalysisHistoryResponse": ".analysis_history_response",
    "AnalysisMethod": ".analysis_method",
    "AnalysisResultResponse": ".analysis_result_response",
    "AnomalyAnalysisResponse": ".anomaly_analysis_response",
    "BatchAnalysisResponse": ".batch_analysis_response",
    "ComparisonExampleResponse": ".comparison_example_response",
    "ConfigurationUpdateRequest": ".configuration_update_request",
    "DrawingListResponse": ".drawing_list_response",
    "DrawingResponse": ".drawing_response",
    "ExpertLabel": ".expert_label",
    "HealthCheckResponse": ".health_check_response",
    "HttpValidationError": ".http_validation_error",
    "InterpretabilityResponse": ".interpretability_response",
    "ModelListResponse": ".model_list_response",
    "ModelStatus": ".model_status",
    "ModelStatusResponse": ".model_status_response",
    "SuccessResponse": ".success_response",
    "SystemConfigurationResponse": ".system_configuration_response",
    "ThresholdUpdateRequest": ".threshold_update_request",
    "TrainingEnvironment": ".training_environment",
    "TrainingJobResponse": ".training_job_response",
    "TrainingReportResponse": ".training_report_response",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "VisionModel": ".vision_model",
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
    "AgeGroupModelResponse",
    "AgeGroupingStrategy",
    "AnalysisHistoryResponse",
    "AnalysisMethod",
    "AnalysisResultResponse",
    "AnomalyAnalysisResponse",
    "BatchAnalysisResponse",
    "ComparisonExampleResponse",
    "ConfigurationUpdateRequest",
    "DrawingListResponse",
    "DrawingResponse",
    "ExpertLabel",
    "HealthCheckResponse",
    "HttpValidationError",
    "InterpretabilityResponse",
    "ModelListResponse",
    "ModelStatus",
    "ModelStatusResponse",
    "SuccessResponse",
    "SystemConfigurationResponse",
    "ThresholdUpdateRequest",
    "TrainingEnvironment",
    "TrainingJobResponse",
    "TrainingReportResponse",
    "ValidationError",
    "ValidationErrorLocItem",
    "VisionModel",
]
