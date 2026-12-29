



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .adaptation_cell import AdaptationCell
    from .adaptation_cell_status import AdaptationCellStatus
    from .adaptation_cell_task import AdaptationCellTask
    from .adaptation_entry import AdaptationEntry
    from .adaptation_entry_task import AdaptationEntryTask
    from .adaptation_plan import AdaptationPlan
    from .adaptation_plan_protocol_id import AdaptationPlanProtocolId
    from .adaptation_plan_tasks_item import AdaptationPlanTasksItem
    from .adaptation_report import AdaptationReport
    from .adaptation_report_protocol_id import AdaptationReportProtocolId
    from .adaptation_report_summary import AdaptationReportSummary
    from .alignment_diagnostic import AlignmentDiagnostic
    from .alignment_diagnostic_stage import AlignmentDiagnosticStage
    from .am_trace import AmTrace
    from .analyzer_config import AnalyzerConfig
    from .analyzer_config_sample_format import AnalyzerConfigSampleFormat
    from .analyzer_config_window import AnalyzerConfigWindow
    from .analyzer_dataset import AnalyzerDataset
    from .analyzer_dataset_kind import AnalyzerDatasetKind
    from .analyzer_source import AnalyzerSource
    from .analyzer_source_info import AnalyzerSourceInfo
    from .analyzer_source_kind import AnalyzerSourceKind
    from .analyzer_source_role import AnalyzerSourceRole
    from .artifact import Artifact
    from .artifact_kind import ArtifactKind
    from .artifact_manifest import ArtifactManifest
    from .baseline_score import BaselineScore
    from .baseline_score_kind import BaselineScoreKind
    from .better_direction import BetterDirection
    from .builtin_dataset_info import BuiltinDatasetInfo
    from .calibration_record import CalibrationRecord
    from .capabilities import Capabilities
    from .capture_alignment import CaptureAlignment
    from .capture_alignment_processing_version import CaptureAlignmentProcessingVersion
    from .capture_alignment_role import CaptureAlignmentRole
    from .capture_ref import CaptureRef
    from .capture_review import CaptureReview
    from .capture_review_status import CaptureReviewStatus
    from .catalog_dataset import CatalogDataset
    from .catalog_dataset_format import CatalogDatasetFormat
    from .catalog_dataset_license import CatalogDatasetLicense
    from .cell_aggregate import CellAggregate
    from .cell_aggregate_task import CellAggregateTask
    from .comparison_pair import ComparisonPair
    from .comparison_report import ComparisonReport
    from .condition import Condition
    from .condition_audit import ConditionAudit
    from .condition_role import ConditionRole
    from .condition_set import ConditionSet
    from .condition_values_value import ConditionValuesValue
    from .constellation_trace import ConstellationTrace
    from .cost_attachment import CostAttachment
    from .cost_values import CostValues
    from .csv_inspection import CsvInspection
    from .csv_issue import CsvIssue
    from .csv_options import CsvOptions
    from .csv_options_format import CsvOptionsFormat
    from .csv_options_header import CsvOptionsHeader
    from .dataset_analysis import DatasetAnalysis
    from .dataset_analysis_version import DatasetAnalysisVersion
    from .dataset_capture import DatasetCapture
    from .dataset_evidence import DatasetEvidence
    from .dataset_evidence_split import DatasetEvidenceSplit
    from .dataset_import_defaults import DatasetImportDefaults
    from .dataset_manifest import DatasetManifest
    from .dataset_origin import DatasetOrigin
    from .dataset_publication import DatasetPublication
    from .dataset_publication_contact_email import DatasetPublicationContactEmail
    from .dataset_publication_status import DatasetPublicationStatus
    from .dataset_ref import DatasetRef
    from .dataset_sample_counts import DatasetSampleCounts
    from .dataset_source import DatasetSource
    from .dataset_source_kind import DatasetSourceKind
    from .dataset_version import DatasetVersion
    from .deploy_export_info import DeployExportInfo
    from .deployment_manifest import DeploymentManifest
    from .device_info import DeviceInfo
    from .diagnostic_item import DiagnosticItem
    from .diagnostic_report import DiagnosticReport
    from .dpd_reference import DpdReference
    from .evaluation_config import EvaluationConfig
    from .evaluation_result import EvaluationResult
    from .evaluation_result_extra_value import EvaluationResultExtraValue
    from .evaluation_result_source import EvaluationResultSource
    from .event_page import EventPage
    from .evidence_bar import EvidenceBar
    from .evidence_type import EvidenceType
    from .execution_config import ExecutionConfig
    from .execution_config_device import ExecutionConfigDevice
    from .execution_evidence import ExecutionEvidence
    from .execution_evidence_state import ExecutionEvidenceState
    from .experiment_config import ExperimentConfig
    from .export_info import ExportInfo
    from .figure_binding import FigureBinding
    from .figure_panel import FigurePanel
    from .figure_panel_kind import FigurePanelKind
    from .figure_panel_signal_node import FigurePanelSignalNode
    from .figure_preview import FigurePreview
    from .figure_source import FigureSource
    from .figure_source_signal_node import FigureSourceSignalNode
    from .figure_sources import FigureSources
    from .figure_spec import FigureSpec
    from .figure_spec_mode import FigureSpecMode
    from .figure_spec_version import FigureSpecVersion
    from .figure_spec_width import FigureSpecWidth
    from .figure_trace import FigureTrace
    from .figure_trace_dash import FigureTraceDash
    from .file_entry_info import FileEntryInfo
    from .file_ref import FileRef
    from .fixed_point_report import FixedPointReport
    from .fixed_point_spec import FixedPointSpec
    from .fixed_point_spec_model_key import FixedPointSpecModelKey
    from .fixed_point_spec_spec_id import FixedPointSpecSpecId
    from .generated_signal import GeneratedSignal
    from .generated_signal_coverage import GeneratedSignalCoverage
    from .generated_signal_kind import GeneratedSignalKind
    from .generator_analysis import GeneratorAnalysis
    from .generator_config import GeneratorConfig
    from .generator_config_cp_mode import GeneratorConfigCpMode
    from .generator_config_length_mode import GeneratorConfigLengthMode
    from .generator_config_multitone_phase import GeneratorConfigMultitonePhase
    from .generator_config_payload_mode import GeneratorConfigPayloadMode
    from .generator_config_pilot_mode import GeneratorConfigPilotMode
    from .generator_config_version import GeneratorConfigVersion
    from .generator_config_waveform import GeneratorConfigWaveform
    from .generator_dataset_response import GeneratorDatasetResponse
    from .generator_preset import GeneratorPreset
    from .generator_preset_family import GeneratorPresetFamily
    from .golden_case import GoldenCase
    from .gpu_load import GpuLoad
    from .hardware_cost_entry import HardwareCostEntry
    from .hardware_cost_entry_source_kind import HardwareCostEntrySourceKind
    from .hardware_cost_entry_source_type import HardwareCostEntrySourceType
    from .hardware_cost_report import HardwareCostReport
    from .hardware_cost_report_protocol_id import HardwareCostReportProtocolId
    from .history_point import HistoryPoint
    from .history_point_split import HistoryPointSplit
    from .http_validation_error import HttpValidationError
    from .import_report import ImportReport
    from .import_report_dataset_status import ImportReportDatasetStatus
    from .import_report_kind import ImportReportKind
    from .import_root_info import ImportRootInfo
    from .init_reference import InitReference
    from .inspection_am import InspectionAm
    from .inspection_am_kind import InspectionAmKind
    from .inspection_constellation import InspectionConstellation
    from .inspection_constellation_status import InspectionConstellationStatus
    from .inspection_iq import InspectionIq
    from .inspection_iq_kind import InspectionIqKind
    from .inspection_iq_mode import InspectionIqMode
    from .inspection_measurement import InspectionMeasurement
    from .inspection_reading import InspectionReading
    from .inspection_reading_status import InspectionReadingStatus
    from .inspection_spectrum import InspectionSpectrum
    from .inspection_spectrum_axis import InspectionSpectrumAxis
    from .inspection_spectrum_kind import InspectionSpectrumKind
    from .inspection_time import InspectionTime
    from .inspection_time_kind import InspectionTimeKind
    from .instrument_record import InstrumentRecord
    from .instrument_record_role import InstrumentRecordRole
    from .iq_trace import IqTrace
    from .lineage_link import LineageLink
    from .lineage_relation import LineageRelation
    from .log_page import LogPage
    from .machine_load import MachineLoad
    from .measured_execution import MeasuredExecution
    from .measured_execution_label import MeasuredExecutionLabel
    from .measurement_conditions import MeasurementConditions
    from .measurement_config import MeasurementConfig
    from .measurement_config_playback import MeasurementConfigPlayback
    from .measurement_config_processing_version import MeasurementConfigProcessingVersion
    from .measurement_config_source import MeasurementConfigSource
    from .measurement_evidence import MeasurementEvidence
    from .measurement_session import MeasurementSession
    from .measurement_session_spec import MeasurementSessionSpec
    from .measurement_session_spec_interval import MeasurementSessionSpecInterval
    from .measurement_session_spec_source import MeasurementSessionSpecSource
    from .measurement_session_spec_version import MeasurementSessionSpecVersion
    from .metric_definition import MetricDefinition
    from .metric_delta import MetricDelta
    from .metric_profile import MetricProfile
    from .metric_stats import MetricStats
    from .metric_status import MetricStatus
    from .metric_value import MetricValue
    from .model_download_info import ModelDownloadInfo
    from .model_evidence import ModelEvidence
    from .model_evidence_role import ModelEvidenceRole
    from .model_evidence_training_path import ModelEvidenceTrainingPath
    from .model_info import ModelInfo
    from .model_spec import ModelSpec
    from .model_spec_parameters_value import ModelSpecParametersValue
    from .pa_analysis import PaAnalysis
    from .pa_input_dataset import PaInputDataset
    from .pa_input_dataset_kind import PaInputDatasetKind
    from .pa_localized_text import PaLocalizedText
    from .pa_parameter import PaParameter
    from .pa_parameter_group import PaParameterGroup
    from .pa_reference import PaReference
    from .pa_reference_seed_policy import PaReferenceSeedPolicy
    from .package_dataset import PackageDataset
    from .package_file import PackageFile
    from .package_manifest import PackageManifest
    from .package_manifest_kind import PackageManifestKind
    from .package_reference import PackageReference
    from .package_reference_role import PackageReferenceRole
    from .param_spec_info import ParamSpecInfo
    from .precision_module import PrecisionModule
    from .preprocess_preview import PreprocessPreview
    from .preprocess_request import PreprocessRequest
    from .preprocessing_params import PreprocessingParams
    from .preprocessing_params_normalize import PreprocessingParamsNormalize
    from .profile_validation import ProfileValidation
    from .publication_capability import PublicationCapability
    from .quantization_config import QuantizationConfig
    from .recipe_info import RecipeInfo
    from .repeat_statistic import RepeatStatistic
    from .repeat_statistic_role import RepeatStatisticRole
    from .resolution_info import ResolutionInfo
    from .resolved_experiment_config import ResolvedExperimentConfig
    from .resource_estimate import ResourceEstimate
    from .resource_estimate_label import ResourceEstimateLabel
    from .resource_status import ResourceStatus
    from .review_band import ReviewBand
    from .review_band_role import ReviewBandRole
    from .review_context import ReviewContext
    from .review_context_version import ReviewContextVersion
    from .review_fact import ReviewFact
    from .rf_conditions import RfConditions
    from .rf_conditions_source import RfConditionsSource
    from .rf_conditions_version import RfConditionsVersion
    from .run_count import RunCount
    from .run_error import RunError
    from .run_event import RunEvent
    from .run_event_type import RunEventType
    from .run_lineage import RunLineage
    from .run_status import RunStatus
    from .run_view import RunView
    from .saved_figure import SavedFigure
    from .scaling_info import ScalingInfo
    from .scaling_info_amplitude_units import ScalingInfoAmplitudeUnits
    from .server_status import ServerStatus
    from .server_status_mode import ServerStatusMode
    from .session_capture import SessionCapture
    from .session_capture_role import SessionCaptureRole
    from .session_info import SessionInfo
    from .severity import Severity
    from .signal_analysis import SignalAnalysis
    from .signal_analysis_schema_version import SignalAnalysisSchemaVersion
    from .signal_dataset import SignalDataset
    from .signal_dataset_kind import SignalDatasetKind
    from .signal_measurement import SignalMeasurement
    from .signal_reference import SignalReference
    from .signal_reference_kind import SignalReferenceKind
    from .signal_spec import SignalSpec
    from .signal_spec_amplitude_units import SignalSpecAmplitudeUnits
    from .signal_stage import SignalStage
    from .signal_stage_symbol import SignalStageSymbol
    from .software_provenance import SoftwareProvenance
    from .source_info_out import SourceInfoOut
    from .source_ref import SourceRef
    from .spectrum_bands import SpectrumBands
    from .spectrum_trace import SpectrumTrace
    from .spectrum_trace_signal_node import SpectrumTraceSignalNode
    from .split_spec import SplitSpec
    from .split_spec_method import SplitSpecMethod
    from .stream_consistency import StreamConsistency
    from .surrogate_coverage import SurrogateCoverage
    from .sweep_aggregate import SweepAggregate
    from .sweep_cell import SweepCell
    from .sweep_cell_status import SweepCellStatus
    from .sweep_draft import SweepDraft
    from .sweep_draft_device import SweepDraftDevice
    from .sweep_draft_mode import SweepDraftMode
    from .sweep_draft_protocol_id import SweepDraftProtocolId
    from .sweep_draft_tasks_item import SweepDraftTasksItem
    from .sweep_method import SweepMethod
    from .sweep_preview import SweepPreview
    from .sweep_record import SweepRecord
    from .sweep_record_status import SweepRecordStatus
    from .sweep_report import SweepReport
    from .synthetic_suite import SyntheticSuite
    from .synthetic_suite_generator import SyntheticSuiteGenerator
    from .synthetic_suite_request import SyntheticSuiteRequest
    from .table_spec import TableSpec
    from .table_spec_function import TableSpecFunction
    from .target_rule import TargetRule
    from .target_rule_better import TargetRuleBetter
    from .task_type import TaskType
    from .tensor_format import TensorFormat
    from .training_config import TrainingConfig
    from .training_config_loss import TrainingConfigLoss
    from .training_config_optimizer import TrainingConfigOptimizer
    from .training_config_reproducibility import TrainingConfigReproducibility
    from .upload_result import UploadResult
    from .upload_validation import UploadValidation
    from .upload_validation_status import UploadValidationStatus
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .verification import Verification
    from .verification_status import VerificationStatus
    from .virtual_pa_model import VirtualPaModel
    from .virtual_pa_model_category import VirtualPaModelCategory
    from .virtual_pa_request import VirtualPaRequest
    from .virtual_pa_simulation import VirtualPaSimulation
    from .virtual_pa_simulation_kind import VirtualPaSimulationKind
    from .waveform_binding import WaveformBinding
    from .waveform_spec import WaveformSpec
    from .waveform_spec_cyclic_prefix import WaveformSpecCyclicPrefix
    from .waveform_spec_modulation import WaveformSpecModulation
    from .waveform_spec_waveform_id import WaveformSpecWaveformId
    from .word_format import WordFormat
    from .worker_info import WorkerInfo
    from .workspace_settings import WorkspaceSettings
    from .workspace_settings_language import WorkspaceSettingsLanguage
_dynamic_imports: typing.Dict[str, str] = {
    "AdaptationCell": ".adaptation_cell",
    "AdaptationCellStatus": ".adaptation_cell_status",
    "AdaptationCellTask": ".adaptation_cell_task",
    "AdaptationEntry": ".adaptation_entry",
    "AdaptationEntryTask": ".adaptation_entry_task",
    "AdaptationPlan": ".adaptation_plan",
    "AdaptationPlanProtocolId": ".adaptation_plan_protocol_id",
    "AdaptationPlanTasksItem": ".adaptation_plan_tasks_item",
    "AdaptationReport": ".adaptation_report",
    "AdaptationReportProtocolId": ".adaptation_report_protocol_id",
    "AdaptationReportSummary": ".adaptation_report_summary",
    "AlignmentDiagnostic": ".alignment_diagnostic",
    "AlignmentDiagnosticStage": ".alignment_diagnostic_stage",
    "AmTrace": ".am_trace",
    "AnalyzerConfig": ".analyzer_config",
    "AnalyzerConfigSampleFormat": ".analyzer_config_sample_format",
    "AnalyzerConfigWindow": ".analyzer_config_window",
    "AnalyzerDataset": ".analyzer_dataset",
    "AnalyzerDatasetKind": ".analyzer_dataset_kind",
    "AnalyzerSource": ".analyzer_source",
    "AnalyzerSourceInfo": ".analyzer_source_info",
    "AnalyzerSourceKind": ".analyzer_source_kind",
    "AnalyzerSourceRole": ".analyzer_source_role",
    "Artifact": ".artifact",
    "ArtifactKind": ".artifact_kind",
    "ArtifactManifest": ".artifact_manifest",
    "BaselineScore": ".baseline_score",
    "BaselineScoreKind": ".baseline_score_kind",
    "BetterDirection": ".better_direction",
    "BuiltinDatasetInfo": ".builtin_dataset_info",
    "CalibrationRecord": ".calibration_record",
    "Capabilities": ".capabilities",
    "CaptureAlignment": ".capture_alignment",
    "CaptureAlignmentProcessingVersion": ".capture_alignment_processing_version",
    "CaptureAlignmentRole": ".capture_alignment_role",
    "CaptureRef": ".capture_ref",
    "CaptureReview": ".capture_review",
    "CaptureReviewStatus": ".capture_review_status",
    "CatalogDataset": ".catalog_dataset",
    "CatalogDatasetFormat": ".catalog_dataset_format",
    "CatalogDatasetLicense": ".catalog_dataset_license",
    "CellAggregate": ".cell_aggregate",
    "CellAggregateTask": ".cell_aggregate_task",
    "ComparisonPair": ".comparison_pair",
    "ComparisonReport": ".comparison_report",
    "Condition": ".condition",
    "ConditionAudit": ".condition_audit",
    "ConditionRole": ".condition_role",
    "ConditionSet": ".condition_set",
    "ConditionValuesValue": ".condition_values_value",
    "ConstellationTrace": ".constellation_trace",
    "CostAttachment": ".cost_attachment",
    "CostValues": ".cost_values",
    "CsvInspection": ".csv_inspection",
    "CsvIssue": ".csv_issue",
    "CsvOptions": ".csv_options",
    "CsvOptionsFormat": ".csv_options_format",
    "CsvOptionsHeader": ".csv_options_header",
    "DatasetAnalysis": ".dataset_analysis",
    "DatasetAnalysisVersion": ".dataset_analysis_version",
    "DatasetCapture": ".dataset_capture",
    "DatasetEvidence": ".dataset_evidence",
    "DatasetEvidenceSplit": ".dataset_evidence_split",
    "DatasetImportDefaults": ".dataset_import_defaults",
    "DatasetManifest": ".dataset_manifest",
    "DatasetOrigin": ".dataset_origin",
    "DatasetPublication": ".dataset_publication",
    "DatasetPublicationContactEmail": ".dataset_publication_contact_email",
    "DatasetPublicationStatus": ".dataset_publication_status",
    "DatasetRef": ".dataset_ref",
    "DatasetSampleCounts": ".dataset_sample_counts",
    "DatasetSource": ".dataset_source",
    "DatasetSourceKind": ".dataset_source_kind",
    "DatasetVersion": ".dataset_version",
    "DeployExportInfo": ".deploy_export_info",
    "DeploymentManifest": ".deployment_manifest",
    "DeviceInfo": ".device_info",
    "DiagnosticItem": ".diagnostic_item",
    "DiagnosticReport": ".diagnostic_report",
    "DpdReference": ".dpd_reference",
    "EvaluationConfig": ".evaluation_config",
    "EvaluationResult": ".evaluation_result",
    "EvaluationResultExtraValue": ".evaluation_result_extra_value",
    "EvaluationResultSource": ".evaluation_result_source",
    "EventPage": ".event_page",
    "EvidenceBar": ".evidence_bar",
    "EvidenceType": ".evidence_type",
    "ExecutionConfig": ".execution_config",
    "ExecutionConfigDevice": ".execution_config_device",
    "ExecutionEvidence": ".execution_evidence",
    "ExecutionEvidenceState": ".execution_evidence_state",
    "ExperimentConfig": ".experiment_config",
    "ExportInfo": ".export_info",
    "FigureBinding": ".figure_binding",
    "FigurePanel": ".figure_panel",
    "FigurePanelKind": ".figure_panel_kind",
    "FigurePanelSignalNode": ".figure_panel_signal_node",
    "FigurePreview": ".figure_preview",
    "FigureSource": ".figure_source",
    "FigureSourceSignalNode": ".figure_source_signal_node",
    "FigureSources": ".figure_sources",
    "FigureSpec": ".figure_spec",
    "FigureSpecMode": ".figure_spec_mode",
    "FigureSpecVersion": ".figure_spec_version",
    "FigureSpecWidth": ".figure_spec_width",
    "FigureTrace": ".figure_trace",
    "FigureTraceDash": ".figure_trace_dash",
    "FileEntryInfo": ".file_entry_info",
    "FileRef": ".file_ref",
    "FixedPointReport": ".fixed_point_report",
    "FixedPointSpec": ".fixed_point_spec",
    "FixedPointSpecModelKey": ".fixed_point_spec_model_key",
    "FixedPointSpecSpecId": ".fixed_point_spec_spec_id",
    "GeneratedSignal": ".generated_signal",
    "GeneratedSignalCoverage": ".generated_signal_coverage",
    "GeneratedSignalKind": ".generated_signal_kind",
    "GeneratorAnalysis": ".generator_analysis",
    "GeneratorConfig": ".generator_config",
    "GeneratorConfigCpMode": ".generator_config_cp_mode",
    "GeneratorConfigLengthMode": ".generator_config_length_mode",
    "GeneratorConfigMultitonePhase": ".generator_config_multitone_phase",
    "GeneratorConfigPayloadMode": ".generator_config_payload_mode",
    "GeneratorConfigPilotMode": ".generator_config_pilot_mode",
    "GeneratorConfigVersion": ".generator_config_version",
    "GeneratorConfigWaveform": ".generator_config_waveform",
    "GeneratorDatasetResponse": ".generator_dataset_response",
    "GeneratorPreset": ".generator_preset",
    "GeneratorPresetFamily": ".generator_preset_family",
    "GoldenCase": ".golden_case",
    "GpuLoad": ".gpu_load",
    "HardwareCostEntry": ".hardware_cost_entry",
    "HardwareCostEntrySourceKind": ".hardware_cost_entry_source_kind",
    "HardwareCostEntrySourceType": ".hardware_cost_entry_source_type",
    "HardwareCostReport": ".hardware_cost_report",
    "HardwareCostReportProtocolId": ".hardware_cost_report_protocol_id",
    "HistoryPoint": ".history_point",
    "HistoryPointSplit": ".history_point_split",
    "HttpValidationError": ".http_validation_error",
    "ImportReport": ".import_report",
    "ImportReportDatasetStatus": ".import_report_dataset_status",
    "ImportReportKind": ".import_report_kind",
    "ImportRootInfo": ".import_root_info",
    "InitReference": ".init_reference",
    "InspectionAm": ".inspection_am",
    "InspectionAmKind": ".inspection_am_kind",
    "InspectionConstellation": ".inspection_constellation",
    "InspectionConstellationStatus": ".inspection_constellation_status",
    "InspectionIq": ".inspection_iq",
    "InspectionIqKind": ".inspection_iq_kind",
    "InspectionIqMode": ".inspection_iq_mode",
    "InspectionMeasurement": ".inspection_measurement",
    "InspectionReading": ".inspection_reading",
    "InspectionReadingStatus": ".inspection_reading_status",
    "InspectionSpectrum": ".inspection_spectrum",
    "InspectionSpectrumAxis": ".inspection_spectrum_axis",
    "InspectionSpectrumKind": ".inspection_spectrum_kind",
    "InspectionTime": ".inspection_time",
    "InspectionTimeKind": ".inspection_time_kind",
    "InstrumentRecord": ".instrument_record",
    "InstrumentRecordRole": ".instrument_record_role",
    "IqTrace": ".iq_trace",
    "LineageLink": ".lineage_link",
    "LineageRelation": ".lineage_relation",
    "LogPage": ".log_page",
    "MachineLoad": ".machine_load",
    "MeasuredExecution": ".measured_execution",
    "MeasuredExecutionLabel": ".measured_execution_label",
    "MeasurementConditions": ".measurement_conditions",
    "MeasurementConfig": ".measurement_config",
    "MeasurementConfigPlayback": ".measurement_config_playback",
    "MeasurementConfigProcessingVersion": ".measurement_config_processing_version",
    "MeasurementConfigSource": ".measurement_config_source",
    "MeasurementEvidence": ".measurement_evidence",
    "MeasurementSession": ".measurement_session",
    "MeasurementSessionSpec": ".measurement_session_spec",
    "MeasurementSessionSpecInterval": ".measurement_session_spec_interval",
    "MeasurementSessionSpecSource": ".measurement_session_spec_source",
    "MeasurementSessionSpecVersion": ".measurement_session_spec_version",
    "MetricDefinition": ".metric_definition",
    "MetricDelta": ".metric_delta",
    "MetricProfile": ".metric_profile",
    "MetricStats": ".metric_stats",
    "MetricStatus": ".metric_status",
    "MetricValue": ".metric_value",
    "ModelDownloadInfo": ".model_download_info",
    "ModelEvidence": ".model_evidence",
    "ModelEvidenceRole": ".model_evidence_role",
    "ModelEvidenceTrainingPath": ".model_evidence_training_path",
    "ModelInfo": ".model_info",
    "ModelSpec": ".model_spec",
    "ModelSpecParametersValue": ".model_spec_parameters_value",
    "PaAnalysis": ".pa_analysis",
    "PaInputDataset": ".pa_input_dataset",
    "PaInputDatasetKind": ".pa_input_dataset_kind",
    "PaLocalizedText": ".pa_localized_text",
    "PaParameter": ".pa_parameter",
    "PaParameterGroup": ".pa_parameter_group",
    "PaReference": ".pa_reference",
    "PaReferenceSeedPolicy": ".pa_reference_seed_policy",
    "PackageDataset": ".package_dataset",
    "PackageFile": ".package_file",
    "PackageManifest": ".package_manifest",
    "PackageManifestKind": ".package_manifest_kind",
    "PackageReference": ".package_reference",
    "PackageReferenceRole": ".package_reference_role",
    "ParamSpecInfo": ".param_spec_info",
    "PrecisionModule": ".precision_module",
    "PreprocessPreview": ".preprocess_preview",
    "PreprocessRequest": ".preprocess_request",
    "PreprocessingParams": ".preprocessing_params",
    "PreprocessingParamsNormalize": ".preprocessing_params_normalize",
    "ProfileValidation": ".profile_validation",
    "PublicationCapability": ".publication_capability",
    "QuantizationConfig": ".quantization_config",
    "RecipeInfo": ".recipe_info",
    "RepeatStatistic": ".repeat_statistic",
    "RepeatStatisticRole": ".repeat_statistic_role",
    "ResolutionInfo": ".resolution_info",
    "ResolvedExperimentConfig": ".resolved_experiment_config",
    "ResourceEstimate": ".resource_estimate",
    "ResourceEstimateLabel": ".resource_estimate_label",
    "ResourceStatus": ".resource_status",
    "ReviewBand": ".review_band",
    "ReviewBandRole": ".review_band_role",
    "ReviewContext": ".review_context",
    "ReviewContextVersion": ".review_context_version",
    "ReviewFact": ".review_fact",
    "RfConditions": ".rf_conditions",
    "RfConditionsSource": ".rf_conditions_source",
    "RfConditionsVersion": ".rf_conditions_version",
    "RunCount": ".run_count",
    "RunError": ".run_error",
    "RunEvent": ".run_event",
    "RunEventType": ".run_event_type",
    "RunLineage": ".run_lineage",
    "RunStatus": ".run_status",
    "RunView": ".run_view",
    "SavedFigure": ".saved_figure",
    "ScalingInfo": ".scaling_info",
    "ScalingInfoAmplitudeUnits": ".scaling_info_amplitude_units",
    "ServerStatus": ".server_status",
    "ServerStatusMode": ".server_status_mode",
    "SessionCapture": ".session_capture",
    "SessionCaptureRole": ".session_capture_role",
    "SessionInfo": ".session_info",
    "Severity": ".severity",
    "SignalAnalysis": ".signal_analysis",
    "SignalAnalysisSchemaVersion": ".signal_analysis_schema_version",
    "SignalDataset": ".signal_dataset",
    "SignalDatasetKind": ".signal_dataset_kind",
    "SignalMeasurement": ".signal_measurement",
    "SignalReference": ".signal_reference",
    "SignalReferenceKind": ".signal_reference_kind",
    "SignalSpec": ".signal_spec",
    "SignalSpecAmplitudeUnits": ".signal_spec_amplitude_units",
    "SignalStage": ".signal_stage",
    "SignalStageSymbol": ".signal_stage_symbol",
    "SoftwareProvenance": ".software_provenance",
    "SourceInfoOut": ".source_info_out",
    "SourceRef": ".source_ref",
    "SpectrumBands": ".spectrum_bands",
    "SpectrumTrace": ".spectrum_trace",
    "SpectrumTraceSignalNode": ".spectrum_trace_signal_node",
    "SplitSpec": ".split_spec",
    "SplitSpecMethod": ".split_spec_method",
    "StreamConsistency": ".stream_consistency",
    "SurrogateCoverage": ".surrogate_coverage",
    "SweepAggregate": ".sweep_aggregate",
    "SweepCell": ".sweep_cell",
    "SweepCellStatus": ".sweep_cell_status",
    "SweepDraft": ".sweep_draft",
    "SweepDraftDevice": ".sweep_draft_device",
    "SweepDraftMode": ".sweep_draft_mode",
    "SweepDraftProtocolId": ".sweep_draft_protocol_id",
    "SweepDraftTasksItem": ".sweep_draft_tasks_item",
    "SweepMethod": ".sweep_method",
    "SweepPreview": ".sweep_preview",
    "SweepRecord": ".sweep_record",
    "SweepRecordStatus": ".sweep_record_status",
    "SweepReport": ".sweep_report",
    "SyntheticSuite": ".synthetic_suite",
    "SyntheticSuiteGenerator": ".synthetic_suite_generator",
    "SyntheticSuiteRequest": ".synthetic_suite_request",
    "TableSpec": ".table_spec",
    "TableSpecFunction": ".table_spec_function",
    "TargetRule": ".target_rule",
    "TargetRuleBetter": ".target_rule_better",
    "TaskType": ".task_type",
    "TensorFormat": ".tensor_format",
    "TrainingConfig": ".training_config",
    "TrainingConfigLoss": ".training_config_loss",
    "TrainingConfigOptimizer": ".training_config_optimizer",
    "TrainingConfigReproducibility": ".training_config_reproducibility",
    "UploadResult": ".upload_result",
    "UploadValidation": ".upload_validation",
    "UploadValidationStatus": ".upload_validation_status",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "Verification": ".verification",
    "VerificationStatus": ".verification_status",
    "VirtualPaModel": ".virtual_pa_model",
    "VirtualPaModelCategory": ".virtual_pa_model_category",
    "VirtualPaRequest": ".virtual_pa_request",
    "VirtualPaSimulation": ".virtual_pa_simulation",
    "VirtualPaSimulationKind": ".virtual_pa_simulation_kind",
    "WaveformBinding": ".waveform_binding",
    "WaveformSpec": ".waveform_spec",
    "WaveformSpecCyclicPrefix": ".waveform_spec_cyclic_prefix",
    "WaveformSpecModulation": ".waveform_spec_modulation",
    "WaveformSpecWaveformId": ".waveform_spec_waveform_id",
    "WordFormat": ".word_format",
    "WorkerInfo": ".worker_info",
    "WorkspaceSettings": ".workspace_settings",
    "WorkspaceSettingsLanguage": ".workspace_settings_language",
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
    "AdaptationCell",
    "AdaptationCellStatus",
    "AdaptationCellTask",
    "AdaptationEntry",
    "AdaptationEntryTask",
    "AdaptationPlan",
    "AdaptationPlanProtocolId",
    "AdaptationPlanTasksItem",
    "AdaptationReport",
    "AdaptationReportProtocolId",
    "AdaptationReportSummary",
    "AlignmentDiagnostic",
    "AlignmentDiagnosticStage",
    "AmTrace",
    "AnalyzerConfig",
    "AnalyzerConfigSampleFormat",
    "AnalyzerConfigWindow",
    "AnalyzerDataset",
    "AnalyzerDatasetKind",
    "AnalyzerSource",
    "AnalyzerSourceInfo",
    "AnalyzerSourceKind",
    "AnalyzerSourceRole",
    "Artifact",
    "ArtifactKind",
    "ArtifactManifest",
    "BaselineScore",
    "BaselineScoreKind",
    "BetterDirection",
    "BuiltinDatasetInfo",
    "CalibrationRecord",
    "Capabilities",
    "CaptureAlignment",
    "CaptureAlignmentProcessingVersion",
    "CaptureAlignmentRole",
    "CaptureRef",
    "CaptureReview",
    "CaptureReviewStatus",
    "CatalogDataset",
    "CatalogDatasetFormat",
    "CatalogDatasetLicense",
    "CellAggregate",
    "CellAggregateTask",
    "ComparisonPair",
    "ComparisonReport",
    "Condition",
    "ConditionAudit",
    "ConditionRole",
    "ConditionSet",
    "ConditionValuesValue",
    "ConstellationTrace",
    "CostAttachment",
    "CostValues",
    "CsvInspection",
    "CsvIssue",
    "CsvOptions",
    "CsvOptionsFormat",
    "CsvOptionsHeader",
    "DatasetAnalysis",
    "DatasetAnalysisVersion",
    "DatasetCapture",
    "DatasetEvidence",
    "DatasetEvidenceSplit",
    "DatasetImportDefaults",
    "DatasetManifest",
    "DatasetOrigin",
    "DatasetPublication",
    "DatasetPublicationContactEmail",
    "DatasetPublicationStatus",
    "DatasetRef",
    "DatasetSampleCounts",
    "DatasetSource",
    "DatasetSourceKind",
    "DatasetVersion",
    "DeployExportInfo",
    "DeploymentManifest",
    "DeviceInfo",
    "DiagnosticItem",
    "DiagnosticReport",
    "DpdReference",
    "EvaluationConfig",
    "EvaluationResult",
    "EvaluationResultExtraValue",
    "EvaluationResultSource",
    "EventPage",
    "EvidenceBar",
    "EvidenceType",
    "ExecutionConfig",
    "ExecutionConfigDevice",
    "ExecutionEvidence",
    "ExecutionEvidenceState",
    "ExperimentConfig",
    "ExportInfo",
    "FigureBinding",
    "FigurePanel",
    "FigurePanelKind",
    "FigurePanelSignalNode",
    "FigurePreview",
    "FigureSource",
    "FigureSourceSignalNode",
    "FigureSources",
    "FigureSpec",
    "FigureSpecMode",
    "FigureSpecVersion",
    "FigureSpecWidth",
    "FigureTrace",
    "FigureTraceDash",
    "FileEntryInfo",
    "FileRef",
    "FixedPointReport",
    "FixedPointSpec",
    "FixedPointSpecModelKey",
    "FixedPointSpecSpecId",
    "GeneratedSignal",
    "GeneratedSignalCoverage",
    "GeneratedSignalKind",
    "GeneratorAnalysis",
    "GeneratorConfig",
    "GeneratorConfigCpMode",
    "GeneratorConfigLengthMode",
    "GeneratorConfigMultitonePhase",
    "GeneratorConfigPayloadMode",
    "GeneratorConfigPilotMode",
    "GeneratorConfigVersion",
    "GeneratorConfigWaveform",
    "GeneratorDatasetResponse",
    "GeneratorPreset",
    "GeneratorPresetFamily",
    "GoldenCase",
    "GpuLoad",
    "HardwareCostEntry",
    "HardwareCostEntrySourceKind",
    "HardwareCostEntrySourceType",
    "HardwareCostReport",
    "HardwareCostReportProtocolId",
    "HistoryPoint",
    "HistoryPointSplit",
    "HttpValidationError",
    "ImportReport",
    "ImportReportDatasetStatus",
    "ImportReportKind",
    "ImportRootInfo",
    "InitReference",
    "InspectionAm",
    "InspectionAmKind",
    "InspectionConstellation",
    "InspectionConstellationStatus",
    "InspectionIq",
    "InspectionIqKind",
    "InspectionIqMode",
    "InspectionMeasurement",
    "InspectionReading",
    "InspectionReadingStatus",
    "InspectionSpectrum",
    "InspectionSpectrumAxis",
    "InspectionSpectrumKind",
    "InspectionTime",
    "InspectionTimeKind",
    "InstrumentRecord",
    "InstrumentRecordRole",
    "IqTrace",
    "LineageLink",
    "LineageRelation",
    "LogPage",
    "MachineLoad",
    "MeasuredExecution",
    "MeasuredExecutionLabel",
    "MeasurementConditions",
    "MeasurementConfig",
    "MeasurementConfigPlayback",
    "MeasurementConfigProcessingVersion",
    "MeasurementConfigSource",
    "MeasurementEvidence",
    "MeasurementSession",
    "MeasurementSessionSpec",
    "MeasurementSessionSpecInterval",
    "MeasurementSessionSpecSource",
    "MeasurementSessionSpecVersion",
    "MetricDefinition",
    "MetricDelta",
    "MetricProfile",
    "MetricStats",
    "MetricStatus",
    "MetricValue",
    "ModelDownloadInfo",
    "ModelEvidence",
    "ModelEvidenceRole",
    "ModelEvidenceTrainingPath",
    "ModelInfo",
    "ModelSpec",
    "ModelSpecParametersValue",
    "PaAnalysis",
    "PaInputDataset",
    "PaInputDatasetKind",
    "PaLocalizedText",
    "PaParameter",
    "PaParameterGroup",
    "PaReference",
    "PaReferenceSeedPolicy",
    "PackageDataset",
    "PackageFile",
    "PackageManifest",
    "PackageManifestKind",
    "PackageReference",
    "PackageReferenceRole",
    "ParamSpecInfo",
    "PrecisionModule",
    "PreprocessPreview",
    "PreprocessRequest",
    "PreprocessingParams",
    "PreprocessingParamsNormalize",
    "ProfileValidation",
    "PublicationCapability",
    "QuantizationConfig",
    "RecipeInfo",
    "RepeatStatistic",
    "RepeatStatisticRole",
    "ResolutionInfo",
    "ResolvedExperimentConfig",
    "ResourceEstimate",
    "ResourceEstimateLabel",
    "ResourceStatus",
    "ReviewBand",
    "ReviewBandRole",
    "ReviewContext",
    "ReviewContextVersion",
    "ReviewFact",
    "RfConditions",
    "RfConditionsSource",
    "RfConditionsVersion",
    "RunCount",
    "RunError",
    "RunEvent",
    "RunEventType",
    "RunLineage",
    "RunStatus",
    "RunView",
    "SavedFigure",
    "ScalingInfo",
    "ScalingInfoAmplitudeUnits",
    "ServerStatus",
    "ServerStatusMode",
    "SessionCapture",
    "SessionCaptureRole",
    "SessionInfo",
    "Severity",
    "SignalAnalysis",
    "SignalAnalysisSchemaVersion",
    "SignalDataset",
    "SignalDatasetKind",
    "SignalMeasurement",
    "SignalReference",
    "SignalReferenceKind",
    "SignalSpec",
    "SignalSpecAmplitudeUnits",
    "SignalStage",
    "SignalStageSymbol",
    "SoftwareProvenance",
    "SourceInfoOut",
    "SourceRef",
    "SpectrumBands",
    "SpectrumTrace",
    "SpectrumTraceSignalNode",
    "SplitSpec",
    "SplitSpecMethod",
    "StreamConsistency",
    "SurrogateCoverage",
    "SweepAggregate",
    "SweepCell",
    "SweepCellStatus",
    "SweepDraft",
    "SweepDraftDevice",
    "SweepDraftMode",
    "SweepDraftProtocolId",
    "SweepDraftTasksItem",
    "SweepMethod",
    "SweepPreview",
    "SweepRecord",
    "SweepRecordStatus",
    "SweepReport",
    "SyntheticSuite",
    "SyntheticSuiteGenerator",
    "SyntheticSuiteRequest",
    "TableSpec",
    "TableSpecFunction",
    "TargetRule",
    "TargetRuleBetter",
    "TaskType",
    "TensorFormat",
    "TrainingConfig",
    "TrainingConfigLoss",
    "TrainingConfigOptimizer",
    "TrainingConfigReproducibility",
    "UploadResult",
    "UploadValidation",
    "UploadValidationStatus",
    "ValidationError",
    "ValidationErrorLocItem",
    "Verification",
    "VerificationStatus",
    "VirtualPaModel",
    "VirtualPaModelCategory",
    "VirtualPaRequest",
    "VirtualPaSimulation",
    "VirtualPaSimulationKind",
    "WaveformBinding",
    "WaveformSpec",
    "WaveformSpecCyclicPrefix",
    "WaveformSpecModulation",
    "WaveformSpecWaveformId",
    "WordFormat",
    "WorkerInfo",
    "WorkspaceSettings",
    "WorkspaceSettingsLanguage",
]
