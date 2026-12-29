



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .google_api_http_body import GoogleApiHttpBody
    from .google_cloud_ml_v1accelerator_config import GoogleCloudMlV1AcceleratorConfig
    from .google_cloud_ml_v1accelerator_config_type import GoogleCloudMlV1AcceleratorConfigType
    from .google_cloud_ml_v1auto_scaling import GoogleCloudMlV1AutoScaling
    from .google_cloud_ml_v1automated_stopping_config import GoogleCloudMlV1AutomatedStoppingConfig
    from .google_cloud_ml_v1automated_stopping_config_decay_curve_automated_stopping_config import (
        GoogleCloudMlV1AutomatedStoppingConfigDecayCurveAutomatedStoppingConfig,
    )
    from .google_cloud_ml_v1automated_stopping_config_median_automated_stopping_config import (
        GoogleCloudMlV1AutomatedStoppingConfigMedianAutomatedStoppingConfig,
    )
    from .google_cloud_ml_v1built_in_algorithm_output import GoogleCloudMlV1BuiltInAlgorithmOutput
    from .google_cloud_ml_v1capability import GoogleCloudMlV1Capability
    from .google_cloud_ml_v1capability_available_accelerators_item import (
        GoogleCloudMlV1CapabilityAvailableAcceleratorsItem,
    )
    from .google_cloud_ml_v1capability_type import GoogleCloudMlV1CapabilityType
    from .google_cloud_ml_v1check_trial_early_stopping_state_metatdata import (
        GoogleCloudMlV1CheckTrialEarlyStoppingStateMetatdata,
    )
    from .google_cloud_ml_v1check_trial_early_stopping_state_response import (
        GoogleCloudMlV1CheckTrialEarlyStoppingStateResponse,
    )
    from .google_cloud_ml_v1config import GoogleCloudMlV1Config
    from .google_cloud_ml_v1container_port import GoogleCloudMlV1ContainerPort
    from .google_cloud_ml_v1container_spec import GoogleCloudMlV1ContainerSpec
    from .google_cloud_ml_v1disk_config import GoogleCloudMlV1DiskConfig
    from .google_cloud_ml_v1encryption_config import GoogleCloudMlV1EncryptionConfig
    from .google_cloud_ml_v1env_var import GoogleCloudMlV1EnvVar
    from .google_cloud_ml_v1explanation_config import GoogleCloudMlV1ExplanationConfig
    from .google_cloud_ml_v1get_config_response import GoogleCloudMlV1GetConfigResponse
    from .google_cloud_ml_v1hyperparameter_output import GoogleCloudMlV1HyperparameterOutput
    from .google_cloud_ml_v1hyperparameter_output_hyperparameter_metric import (
        GoogleCloudMlV1HyperparameterOutputHyperparameterMetric,
    )
    from .google_cloud_ml_v1hyperparameter_output_state import GoogleCloudMlV1HyperparameterOutputState
    from .google_cloud_ml_v1hyperparameter_spec import GoogleCloudMlV1HyperparameterSpec
    from .google_cloud_ml_v1hyperparameter_spec_algorithm import GoogleCloudMlV1HyperparameterSpecAlgorithm
    from .google_cloud_ml_v1hyperparameter_spec_goal import GoogleCloudMlV1HyperparameterSpecGoal
    from .google_cloud_ml_v1integrated_gradients_attribution import GoogleCloudMlV1IntegratedGradientsAttribution
    from .google_cloud_ml_v1job import GoogleCloudMlV1Job
    from .google_cloud_ml_v1job_state import GoogleCloudMlV1JobState
    from .google_cloud_ml_v1list_jobs_response import GoogleCloudMlV1ListJobsResponse
    from .google_cloud_ml_v1list_locations_response import GoogleCloudMlV1ListLocationsResponse
    from .google_cloud_ml_v1list_models_response import GoogleCloudMlV1ListModelsResponse
    from .google_cloud_ml_v1list_optimal_trials_response import GoogleCloudMlV1ListOptimalTrialsResponse
    from .google_cloud_ml_v1list_studies_response import GoogleCloudMlV1ListStudiesResponse
    from .google_cloud_ml_v1list_trials_response import GoogleCloudMlV1ListTrialsResponse
    from .google_cloud_ml_v1list_versions_response import GoogleCloudMlV1ListVersionsResponse
    from .google_cloud_ml_v1location import GoogleCloudMlV1Location
    from .google_cloud_ml_v1manual_scaling import GoogleCloudMlV1ManualScaling
    from .google_cloud_ml_v1measurement import GoogleCloudMlV1Measurement
    from .google_cloud_ml_v1measurement_metric import GoogleCloudMlV1MeasurementMetric
    from .google_cloud_ml_v1metric_spec import GoogleCloudMlV1MetricSpec
    from .google_cloud_ml_v1metric_spec_name import GoogleCloudMlV1MetricSpecName
    from .google_cloud_ml_v1model import GoogleCloudMlV1Model
    from .google_cloud_ml_v1operation_metadata import GoogleCloudMlV1OperationMetadata
    from .google_cloud_ml_v1operation_metadata_operation_type import GoogleCloudMlV1OperationMetadataOperationType
    from .google_cloud_ml_v1parameter_spec import GoogleCloudMlV1ParameterSpec
    from .google_cloud_ml_v1parameter_spec_scale_type import GoogleCloudMlV1ParameterSpecScaleType
    from .google_cloud_ml_v1parameter_spec_type import GoogleCloudMlV1ParameterSpecType
    from .google_cloud_ml_v1prediction_input import GoogleCloudMlV1PredictionInput
    from .google_cloud_ml_v1prediction_input_data_format import GoogleCloudMlV1PredictionInputDataFormat
    from .google_cloud_ml_v1prediction_input_output_data_format import GoogleCloudMlV1PredictionInputOutputDataFormat
    from .google_cloud_ml_v1prediction_output import GoogleCloudMlV1PredictionOutput
    from .google_cloud_ml_v1replica_config import GoogleCloudMlV1ReplicaConfig
    from .google_cloud_ml_v1request_logging_config import GoogleCloudMlV1RequestLoggingConfig
    from .google_cloud_ml_v1route_map import GoogleCloudMlV1RouteMap
    from .google_cloud_ml_v1sampled_shapley_attribution import GoogleCloudMlV1SampledShapleyAttribution
    from .google_cloud_ml_v1scheduling import GoogleCloudMlV1Scheduling
    from .google_cloud_ml_v1study import GoogleCloudMlV1Study
    from .google_cloud_ml_v1study_config import GoogleCloudMlV1StudyConfig
    from .google_cloud_ml_v1study_config_algorithm import GoogleCloudMlV1StudyConfigAlgorithm
    from .google_cloud_ml_v1study_config_metric_spec import GoogleCloudMlV1StudyConfigMetricSpec
    from .google_cloud_ml_v1study_config_metric_spec_goal import GoogleCloudMlV1StudyConfigMetricSpecGoal
    from .google_cloud_ml_v1study_config_parameter_spec import GoogleCloudMlV1StudyConfigParameterSpec
    from .google_cloud_ml_v1study_config_parameter_spec_categorical_value_spec import (
        GoogleCloudMlV1StudyConfigParameterSpecCategoricalValueSpec,
    )
    from .google_cloud_ml_v1study_config_parameter_spec_discrete_value_spec import (
        GoogleCloudMlV1StudyConfigParameterSpecDiscreteValueSpec,
    )
    from .google_cloud_ml_v1study_config_parameter_spec_double_value_spec import (
        GoogleCloudMlV1StudyConfigParameterSpecDoubleValueSpec,
    )
    from .google_cloud_ml_v1study_config_parameter_spec_integer_value_spec import (
        GoogleCloudMlV1StudyConfigParameterSpecIntegerValueSpec,
    )
    from .google_cloud_ml_v1study_config_parameter_spec_matching_parent_categorical_value_spec import (
        GoogleCloudMlV1StudyConfigParameterSpecMatchingParentCategoricalValueSpec,
    )
    from .google_cloud_ml_v1study_config_parameter_spec_matching_parent_discrete_value_spec import (
        GoogleCloudMlV1StudyConfigParameterSpecMatchingParentDiscreteValueSpec,
    )
    from .google_cloud_ml_v1study_config_parameter_spec_matching_parent_int_value_spec import (
        GoogleCloudMlV1StudyConfigParameterSpecMatchingParentIntValueSpec,
    )
    from .google_cloud_ml_v1study_config_parameter_spec_scale_type import (
        GoogleCloudMlV1StudyConfigParameterSpecScaleType,
    )
    from .google_cloud_ml_v1study_config_parameter_spec_type import GoogleCloudMlV1StudyConfigParameterSpecType
    from .google_cloud_ml_v1study_state import GoogleCloudMlV1StudyState
    from .google_cloud_ml_v1suggest_trials_metadata import GoogleCloudMlV1SuggestTrialsMetadata
    from .google_cloud_ml_v1suggest_trials_response import GoogleCloudMlV1SuggestTrialsResponse
    from .google_cloud_ml_v1suggest_trials_response_study_state import GoogleCloudMlV1SuggestTrialsResponseStudyState
    from .google_cloud_ml_v1training_input import GoogleCloudMlV1TrainingInput
    from .google_cloud_ml_v1training_input_scale_tier import GoogleCloudMlV1TrainingInputScaleTier
    from .google_cloud_ml_v1training_output import GoogleCloudMlV1TrainingOutput
    from .google_cloud_ml_v1trial import GoogleCloudMlV1Trial
    from .google_cloud_ml_v1trial_parameter import GoogleCloudMlV1TrialParameter
    from .google_cloud_ml_v1trial_state import GoogleCloudMlV1TrialState
    from .google_cloud_ml_v1version import GoogleCloudMlV1Version
    from .google_cloud_ml_v1version_framework import GoogleCloudMlV1VersionFramework
    from .google_cloud_ml_v1version_state import GoogleCloudMlV1VersionState
    from .google_cloud_ml_v1xrai_attribution import GoogleCloudMlV1XraiAttribution
    from .google_iam_v1audit_config import GoogleIamV1AuditConfig
    from .google_iam_v1audit_log_config import GoogleIamV1AuditLogConfig
    from .google_iam_v1audit_log_config_log_type import GoogleIamV1AuditLogConfigLogType
    from .google_iam_v1binding import GoogleIamV1Binding
    from .google_iam_v1policy import GoogleIamV1Policy
    from .google_iam_v1test_iam_permissions_response import GoogleIamV1TestIamPermissionsResponse
    from .google_longrunning_list_operations_response import GoogleLongrunningListOperationsResponse
    from .google_longrunning_operation import GoogleLongrunningOperation
    from .google_protobuf_empty import GoogleProtobufEmpty
    from .google_rpc_status import GoogleRpcStatus
    from .google_type_expr import GoogleTypeExpr
    from .oauth_scope import OauthScope
_dynamic_imports: typing.Dict[str, str] = {
    "GoogleApiHttpBody": ".google_api_http_body",
    "GoogleCloudMlV1AcceleratorConfig": ".google_cloud_ml_v1accelerator_config",
    "GoogleCloudMlV1AcceleratorConfigType": ".google_cloud_ml_v1accelerator_config_type",
    "GoogleCloudMlV1AutoScaling": ".google_cloud_ml_v1auto_scaling",
    "GoogleCloudMlV1AutomatedStoppingConfig": ".google_cloud_ml_v1automated_stopping_config",
    "GoogleCloudMlV1AutomatedStoppingConfigDecayCurveAutomatedStoppingConfig": ".google_cloud_ml_v1automated_stopping_config_decay_curve_automated_stopping_config",
    "GoogleCloudMlV1AutomatedStoppingConfigMedianAutomatedStoppingConfig": ".google_cloud_ml_v1automated_stopping_config_median_automated_stopping_config",
    "GoogleCloudMlV1BuiltInAlgorithmOutput": ".google_cloud_ml_v1built_in_algorithm_output",
    "GoogleCloudMlV1Capability": ".google_cloud_ml_v1capability",
    "GoogleCloudMlV1CapabilityAvailableAcceleratorsItem": ".google_cloud_ml_v1capability_available_accelerators_item",
    "GoogleCloudMlV1CapabilityType": ".google_cloud_ml_v1capability_type",
    "GoogleCloudMlV1CheckTrialEarlyStoppingStateMetatdata": ".google_cloud_ml_v1check_trial_early_stopping_state_metatdata",
    "GoogleCloudMlV1CheckTrialEarlyStoppingStateResponse": ".google_cloud_ml_v1check_trial_early_stopping_state_response",
    "GoogleCloudMlV1Config": ".google_cloud_ml_v1config",
    "GoogleCloudMlV1ContainerPort": ".google_cloud_ml_v1container_port",
    "GoogleCloudMlV1ContainerSpec": ".google_cloud_ml_v1container_spec",
    "GoogleCloudMlV1DiskConfig": ".google_cloud_ml_v1disk_config",
    "GoogleCloudMlV1EncryptionConfig": ".google_cloud_ml_v1encryption_config",
    "GoogleCloudMlV1EnvVar": ".google_cloud_ml_v1env_var",
    "GoogleCloudMlV1ExplanationConfig": ".google_cloud_ml_v1explanation_config",
    "GoogleCloudMlV1GetConfigResponse": ".google_cloud_ml_v1get_config_response",
    "GoogleCloudMlV1HyperparameterOutput": ".google_cloud_ml_v1hyperparameter_output",
    "GoogleCloudMlV1HyperparameterOutputHyperparameterMetric": ".google_cloud_ml_v1hyperparameter_output_hyperparameter_metric",
    "GoogleCloudMlV1HyperparameterOutputState": ".google_cloud_ml_v1hyperparameter_output_state",
    "GoogleCloudMlV1HyperparameterSpec": ".google_cloud_ml_v1hyperparameter_spec",
    "GoogleCloudMlV1HyperparameterSpecAlgorithm": ".google_cloud_ml_v1hyperparameter_spec_algorithm",
    "GoogleCloudMlV1HyperparameterSpecGoal": ".google_cloud_ml_v1hyperparameter_spec_goal",
    "GoogleCloudMlV1IntegratedGradientsAttribution": ".google_cloud_ml_v1integrated_gradients_attribution",
    "GoogleCloudMlV1Job": ".google_cloud_ml_v1job",
    "GoogleCloudMlV1JobState": ".google_cloud_ml_v1job_state",
    "GoogleCloudMlV1ListJobsResponse": ".google_cloud_ml_v1list_jobs_response",
    "GoogleCloudMlV1ListLocationsResponse": ".google_cloud_ml_v1list_locations_response",
    "GoogleCloudMlV1ListModelsResponse": ".google_cloud_ml_v1list_models_response",
    "GoogleCloudMlV1ListOptimalTrialsResponse": ".google_cloud_ml_v1list_optimal_trials_response",
    "GoogleCloudMlV1ListStudiesResponse": ".google_cloud_ml_v1list_studies_response",
    "GoogleCloudMlV1ListTrialsResponse": ".google_cloud_ml_v1list_trials_response",
    "GoogleCloudMlV1ListVersionsResponse": ".google_cloud_ml_v1list_versions_response",
    "GoogleCloudMlV1Location": ".google_cloud_ml_v1location",
    "GoogleCloudMlV1ManualScaling": ".google_cloud_ml_v1manual_scaling",
    "GoogleCloudMlV1Measurement": ".google_cloud_ml_v1measurement",
    "GoogleCloudMlV1MeasurementMetric": ".google_cloud_ml_v1measurement_metric",
    "GoogleCloudMlV1MetricSpec": ".google_cloud_ml_v1metric_spec",
    "GoogleCloudMlV1MetricSpecName": ".google_cloud_ml_v1metric_spec_name",
    "GoogleCloudMlV1Model": ".google_cloud_ml_v1model",
    "GoogleCloudMlV1OperationMetadata": ".google_cloud_ml_v1operation_metadata",
    "GoogleCloudMlV1OperationMetadataOperationType": ".google_cloud_ml_v1operation_metadata_operation_type",
    "GoogleCloudMlV1ParameterSpec": ".google_cloud_ml_v1parameter_spec",
    "GoogleCloudMlV1ParameterSpecScaleType": ".google_cloud_ml_v1parameter_spec_scale_type",
    "GoogleCloudMlV1ParameterSpecType": ".google_cloud_ml_v1parameter_spec_type",
    "GoogleCloudMlV1PredictionInput": ".google_cloud_ml_v1prediction_input",
    "GoogleCloudMlV1PredictionInputDataFormat": ".google_cloud_ml_v1prediction_input_data_format",
    "GoogleCloudMlV1PredictionInputOutputDataFormat": ".google_cloud_ml_v1prediction_input_output_data_format",
    "GoogleCloudMlV1PredictionOutput": ".google_cloud_ml_v1prediction_output",
    "GoogleCloudMlV1ReplicaConfig": ".google_cloud_ml_v1replica_config",
    "GoogleCloudMlV1RequestLoggingConfig": ".google_cloud_ml_v1request_logging_config",
    "GoogleCloudMlV1RouteMap": ".google_cloud_ml_v1route_map",
    "GoogleCloudMlV1SampledShapleyAttribution": ".google_cloud_ml_v1sampled_shapley_attribution",
    "GoogleCloudMlV1Scheduling": ".google_cloud_ml_v1scheduling",
    "GoogleCloudMlV1Study": ".google_cloud_ml_v1study",
    "GoogleCloudMlV1StudyConfig": ".google_cloud_ml_v1study_config",
    "GoogleCloudMlV1StudyConfigAlgorithm": ".google_cloud_ml_v1study_config_algorithm",
    "GoogleCloudMlV1StudyConfigMetricSpec": ".google_cloud_ml_v1study_config_metric_spec",
    "GoogleCloudMlV1StudyConfigMetricSpecGoal": ".google_cloud_ml_v1study_config_metric_spec_goal",
    "GoogleCloudMlV1StudyConfigParameterSpec": ".google_cloud_ml_v1study_config_parameter_spec",
    "GoogleCloudMlV1StudyConfigParameterSpecCategoricalValueSpec": ".google_cloud_ml_v1study_config_parameter_spec_categorical_value_spec",
    "GoogleCloudMlV1StudyConfigParameterSpecDiscreteValueSpec": ".google_cloud_ml_v1study_config_parameter_spec_discrete_value_spec",
    "GoogleCloudMlV1StudyConfigParameterSpecDoubleValueSpec": ".google_cloud_ml_v1study_config_parameter_spec_double_value_spec",
    "GoogleCloudMlV1StudyConfigParameterSpecIntegerValueSpec": ".google_cloud_ml_v1study_config_parameter_spec_integer_value_spec",
    "GoogleCloudMlV1StudyConfigParameterSpecMatchingParentCategoricalValueSpec": ".google_cloud_ml_v1study_config_parameter_spec_matching_parent_categorical_value_spec",
    "GoogleCloudMlV1StudyConfigParameterSpecMatchingParentDiscreteValueSpec": ".google_cloud_ml_v1study_config_parameter_spec_matching_parent_discrete_value_spec",
    "GoogleCloudMlV1StudyConfigParameterSpecMatchingParentIntValueSpec": ".google_cloud_ml_v1study_config_parameter_spec_matching_parent_int_value_spec",
    "GoogleCloudMlV1StudyConfigParameterSpecScaleType": ".google_cloud_ml_v1study_config_parameter_spec_scale_type",
    "GoogleCloudMlV1StudyConfigParameterSpecType": ".google_cloud_ml_v1study_config_parameter_spec_type",
    "GoogleCloudMlV1StudyState": ".google_cloud_ml_v1study_state",
    "GoogleCloudMlV1SuggestTrialsMetadata": ".google_cloud_ml_v1suggest_trials_metadata",
    "GoogleCloudMlV1SuggestTrialsResponse": ".google_cloud_ml_v1suggest_trials_response",
    "GoogleCloudMlV1SuggestTrialsResponseStudyState": ".google_cloud_ml_v1suggest_trials_response_study_state",
    "GoogleCloudMlV1TrainingInput": ".google_cloud_ml_v1training_input",
    "GoogleCloudMlV1TrainingInputScaleTier": ".google_cloud_ml_v1training_input_scale_tier",
    "GoogleCloudMlV1TrainingOutput": ".google_cloud_ml_v1training_output",
    "GoogleCloudMlV1Trial": ".google_cloud_ml_v1trial",
    "GoogleCloudMlV1TrialParameter": ".google_cloud_ml_v1trial_parameter",
    "GoogleCloudMlV1TrialState": ".google_cloud_ml_v1trial_state",
    "GoogleCloudMlV1Version": ".google_cloud_ml_v1version",
    "GoogleCloudMlV1VersionFramework": ".google_cloud_ml_v1version_framework",
    "GoogleCloudMlV1VersionState": ".google_cloud_ml_v1version_state",
    "GoogleCloudMlV1XraiAttribution": ".google_cloud_ml_v1xrai_attribution",
    "GoogleIamV1AuditConfig": ".google_iam_v1audit_config",
    "GoogleIamV1AuditLogConfig": ".google_iam_v1audit_log_config",
    "GoogleIamV1AuditLogConfigLogType": ".google_iam_v1audit_log_config_log_type",
    "GoogleIamV1Binding": ".google_iam_v1binding",
    "GoogleIamV1Policy": ".google_iam_v1policy",
    "GoogleIamV1TestIamPermissionsResponse": ".google_iam_v1test_iam_permissions_response",
    "GoogleLongrunningListOperationsResponse": ".google_longrunning_list_operations_response",
    "GoogleLongrunningOperation": ".google_longrunning_operation",
    "GoogleProtobufEmpty": ".google_protobuf_empty",
    "GoogleRpcStatus": ".google_rpc_status",
    "GoogleTypeExpr": ".google_type_expr",
    "OauthScope": ".oauth_scope",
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
    "GoogleApiHttpBody",
    "GoogleCloudMlV1AcceleratorConfig",
    "GoogleCloudMlV1AcceleratorConfigType",
    "GoogleCloudMlV1AutoScaling",
    "GoogleCloudMlV1AutomatedStoppingConfig",
    "GoogleCloudMlV1AutomatedStoppingConfigDecayCurveAutomatedStoppingConfig",
    "GoogleCloudMlV1AutomatedStoppingConfigMedianAutomatedStoppingConfig",
    "GoogleCloudMlV1BuiltInAlgorithmOutput",
    "GoogleCloudMlV1Capability",
    "GoogleCloudMlV1CapabilityAvailableAcceleratorsItem",
    "GoogleCloudMlV1CapabilityType",
    "GoogleCloudMlV1CheckTrialEarlyStoppingStateMetatdata",
    "GoogleCloudMlV1CheckTrialEarlyStoppingStateResponse",
    "GoogleCloudMlV1Config",
    "GoogleCloudMlV1ContainerPort",
    "GoogleCloudMlV1ContainerSpec",
    "GoogleCloudMlV1DiskConfig",
    "GoogleCloudMlV1EncryptionConfig",
    "GoogleCloudMlV1EnvVar",
    "GoogleCloudMlV1ExplanationConfig",
    "GoogleCloudMlV1GetConfigResponse",
    "GoogleCloudMlV1HyperparameterOutput",
    "GoogleCloudMlV1HyperparameterOutputHyperparameterMetric",
    "GoogleCloudMlV1HyperparameterOutputState",
    "GoogleCloudMlV1HyperparameterSpec",
    "GoogleCloudMlV1HyperparameterSpecAlgorithm",
    "GoogleCloudMlV1HyperparameterSpecGoal",
    "GoogleCloudMlV1IntegratedGradientsAttribution",
    "GoogleCloudMlV1Job",
    "GoogleCloudMlV1JobState",
    "GoogleCloudMlV1ListJobsResponse",
    "GoogleCloudMlV1ListLocationsResponse",
    "GoogleCloudMlV1ListModelsResponse",
    "GoogleCloudMlV1ListOptimalTrialsResponse",
    "GoogleCloudMlV1ListStudiesResponse",
    "GoogleCloudMlV1ListTrialsResponse",
    "GoogleCloudMlV1ListVersionsResponse",
    "GoogleCloudMlV1Location",
    "GoogleCloudMlV1ManualScaling",
    "GoogleCloudMlV1Measurement",
    "GoogleCloudMlV1MeasurementMetric",
    "GoogleCloudMlV1MetricSpec",
    "GoogleCloudMlV1MetricSpecName",
    "GoogleCloudMlV1Model",
    "GoogleCloudMlV1OperationMetadata",
    "GoogleCloudMlV1OperationMetadataOperationType",
    "GoogleCloudMlV1ParameterSpec",
    "GoogleCloudMlV1ParameterSpecScaleType",
    "GoogleCloudMlV1ParameterSpecType",
    "GoogleCloudMlV1PredictionInput",
    "GoogleCloudMlV1PredictionInputDataFormat",
    "GoogleCloudMlV1PredictionInputOutputDataFormat",
    "GoogleCloudMlV1PredictionOutput",
    "GoogleCloudMlV1ReplicaConfig",
    "GoogleCloudMlV1RequestLoggingConfig",
    "GoogleCloudMlV1RouteMap",
    "GoogleCloudMlV1SampledShapleyAttribution",
    "GoogleCloudMlV1Scheduling",
    "GoogleCloudMlV1Study",
    "GoogleCloudMlV1StudyConfig",
    "GoogleCloudMlV1StudyConfigAlgorithm",
    "GoogleCloudMlV1StudyConfigMetricSpec",
    "GoogleCloudMlV1StudyConfigMetricSpecGoal",
    "GoogleCloudMlV1StudyConfigParameterSpec",
    "GoogleCloudMlV1StudyConfigParameterSpecCategoricalValueSpec",
    "GoogleCloudMlV1StudyConfigParameterSpecDiscreteValueSpec",
    "GoogleCloudMlV1StudyConfigParameterSpecDoubleValueSpec",
    "GoogleCloudMlV1StudyConfigParameterSpecIntegerValueSpec",
    "GoogleCloudMlV1StudyConfigParameterSpecMatchingParentCategoricalValueSpec",
    "GoogleCloudMlV1StudyConfigParameterSpecMatchingParentDiscreteValueSpec",
    "GoogleCloudMlV1StudyConfigParameterSpecMatchingParentIntValueSpec",
    "GoogleCloudMlV1StudyConfigParameterSpecScaleType",
    "GoogleCloudMlV1StudyConfigParameterSpecType",
    "GoogleCloudMlV1StudyState",
    "GoogleCloudMlV1SuggestTrialsMetadata",
    "GoogleCloudMlV1SuggestTrialsResponse",
    "GoogleCloudMlV1SuggestTrialsResponseStudyState",
    "GoogleCloudMlV1TrainingInput",
    "GoogleCloudMlV1TrainingInputScaleTier",
    "GoogleCloudMlV1TrainingOutput",
    "GoogleCloudMlV1Trial",
    "GoogleCloudMlV1TrialParameter",
    "GoogleCloudMlV1TrialState",
    "GoogleCloudMlV1Version",
    "GoogleCloudMlV1VersionFramework",
    "GoogleCloudMlV1VersionState",
    "GoogleCloudMlV1XraiAttribution",
    "GoogleIamV1AuditConfig",
    "GoogleIamV1AuditLogConfig",
    "GoogleIamV1AuditLogConfigLogType",
    "GoogleIamV1Binding",
    "GoogleIamV1Policy",
    "GoogleIamV1TestIamPermissionsResponse",
    "GoogleLongrunningListOperationsResponse",
    "GoogleLongrunningOperation",
    "GoogleProtobufEmpty",
    "GoogleRpcStatus",
    "GoogleTypeExpr",
    "OauthScope",
]
