



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .conversion_result import ConversionResult
    from .conversion_result_converted_type import ConversionResultConvertedType
    from .conversion_result_original_type import ConversionResultOriginalType
    from .cycle import Cycle
    from .daily_lookup import DailyLookup
    from .day import Day
    from .day_with_prescriptions import DayWithPrescriptions
    from .day_with_prescriptions_prescriptions_item import DayWithPrescriptionsPrescriptionsItem
    from .enrollment import Enrollment
    from .enrollment_program import EnrollmentProgram
    from .enrollment_response import EnrollmentResponse
    from .enrollment_response_data import EnrollmentResponseData
    from .enrollment_response_data_current_workout_session import EnrollmentResponseDataCurrentWorkoutSession
    from .enrollment_response_data_current_workout_session_status import (
        EnrollmentResponseDataCurrentWorkoutSessionStatus,
    )
    from .enrollment_response_data_cycle_status import EnrollmentResponseDataCycleStatus
    from .enrollment_response_data_enrollment_status import EnrollmentResponseDataEnrollmentStatus
    from .enrollment_response_data_program import EnrollmentResponseDataProgram
    from .enrollment_response_data_state import EnrollmentResponseDataState
    from .enrollment_response_data_week_status import EnrollmentResponseDataWeekStatus
    from .enrollment_state import EnrollmentState
    from .error_response import ErrorResponse
    from .fixed_set_scheme import FixedSetScheme
    from .generated_set import GeneratedSet
    from .health_response import HealthResponse
    from .lift import Lift
    from .lift_max import LiftMax
    from .lift_max_type import LiftMaxType
    from .lift_max_with_warnings import LiftMaxWithWarnings
    from .load_strategy import LoadStrategy
    from .load_strategy_max_type import LoadStrategyMaxType
    from .load_strategy_type import LoadStrategyType
    from .manual_trigger_response import ManualTriggerResponse
    from .manual_trigger_response_results_item import ManualTriggerResponseResultsItem
    from .manual_trigger_response_results_item_result import ManualTriggerResponseResultsItemResult
    from .paginated_cycles import PaginatedCycles
    from .paginated_daily_lookups import PaginatedDailyLookups
    from .paginated_days import PaginatedDays
    from .paginated_lift_maxes import PaginatedLiftMaxes
    from .paginated_lifts import PaginatedLifts
    from .paginated_prescriptions import PaginatedPrescriptions
    from .paginated_programs import PaginatedPrograms
    from .paginated_progression_history import PaginatedProgressionHistory
    from .paginated_progressions import PaginatedProgressions
    from .paginated_weekly_lookups import PaginatedWeeklyLookups
    from .paginated_weeks import PaginatedWeeks
    from .pagination_meta import PaginationMeta
    from .prescription import Prescription
    from .program_detail import ProgramDetail
    from .program_detail_cycle import ProgramDetailCycle
    from .program_detail_cycle_weeks_item import ProgramDetailCycleWeeksItem
    from .program_detail_daily_lookup import ProgramDetailDailyLookup
    from .program_detail_weekly_lookup import ProgramDetailWeeklyLookup
    from .program_list_item import ProgramListItem
    from .program_progression import ProgramProgression
    from .progression import Progression
    from .progression_history_entry import ProgressionHistoryEntry
    from .progression_type import ProgressionType
    from .ramp_set_scheme import RampSetScheme
    from .ramp_set_scheme_sets_item import RampSetSchemeSetsItem
    from .resolve_batch_response import ResolveBatchResponse
    from .resolve_batch_response_results_item import ResolveBatchResponseResultsItem
    from .resolve_batch_response_results_item_status import ResolveBatchResponseResultsItemStatus
    from .resolved_prescription import ResolvedPrescription
    from .resolved_prescription_lift import ResolvedPrescriptionLift
    from .set_scheme import SetScheme, SetScheme_Fixed, SetScheme_Ramp
    from .week import Week
    from .week_with_days import WeekWithDays
    from .week_with_days_days_item import WeekWithDaysDaysItem
    from .weekly_lookup import WeeklyLookup
    from .workout import Workout
    from .workout_exercises_item import WorkoutExercisesItem
    from .workout_exercises_item_lift import WorkoutExercisesItemLift
    from .workout_session import WorkoutSession
    from .workout_session_data_response import WorkoutSessionDataResponse
    from .workout_session_list_response import WorkoutSessionListResponse
    from .workout_session_status import WorkoutSessionStatus
_dynamic_imports: typing.Dict[str, str] = {
    "ConversionResult": ".conversion_result",
    "ConversionResultConvertedType": ".conversion_result_converted_type",
    "ConversionResultOriginalType": ".conversion_result_original_type",
    "Cycle": ".cycle",
    "DailyLookup": ".daily_lookup",
    "Day": ".day",
    "DayWithPrescriptions": ".day_with_prescriptions",
    "DayWithPrescriptionsPrescriptionsItem": ".day_with_prescriptions_prescriptions_item",
    "Enrollment": ".enrollment",
    "EnrollmentProgram": ".enrollment_program",
    "EnrollmentResponse": ".enrollment_response",
    "EnrollmentResponseData": ".enrollment_response_data",
    "EnrollmentResponseDataCurrentWorkoutSession": ".enrollment_response_data_current_workout_session",
    "EnrollmentResponseDataCurrentWorkoutSessionStatus": ".enrollment_response_data_current_workout_session_status",
    "EnrollmentResponseDataCycleStatus": ".enrollment_response_data_cycle_status",
    "EnrollmentResponseDataEnrollmentStatus": ".enrollment_response_data_enrollment_status",
    "EnrollmentResponseDataProgram": ".enrollment_response_data_program",
    "EnrollmentResponseDataState": ".enrollment_response_data_state",
    "EnrollmentResponseDataWeekStatus": ".enrollment_response_data_week_status",
    "EnrollmentState": ".enrollment_state",
    "ErrorResponse": ".error_response",
    "FixedSetScheme": ".fixed_set_scheme",
    "GeneratedSet": ".generated_set",
    "HealthResponse": ".health_response",
    "Lift": ".lift",
    "LiftMax": ".lift_max",
    "LiftMaxType": ".lift_max_type",
    "LiftMaxWithWarnings": ".lift_max_with_warnings",
    "LoadStrategy": ".load_strategy",
    "LoadStrategyMaxType": ".load_strategy_max_type",
    "LoadStrategyType": ".load_strategy_type",
    "ManualTriggerResponse": ".manual_trigger_response",
    "ManualTriggerResponseResultsItem": ".manual_trigger_response_results_item",
    "ManualTriggerResponseResultsItemResult": ".manual_trigger_response_results_item_result",
    "PaginatedCycles": ".paginated_cycles",
    "PaginatedDailyLookups": ".paginated_daily_lookups",
    "PaginatedDays": ".paginated_days",
    "PaginatedLiftMaxes": ".paginated_lift_maxes",
    "PaginatedLifts": ".paginated_lifts",
    "PaginatedPrescriptions": ".paginated_prescriptions",
    "PaginatedPrograms": ".paginated_programs",
    "PaginatedProgressionHistory": ".paginated_progression_history",
    "PaginatedProgressions": ".paginated_progressions",
    "PaginatedWeeklyLookups": ".paginated_weekly_lookups",
    "PaginatedWeeks": ".paginated_weeks",
    "PaginationMeta": ".pagination_meta",
    "Prescription": ".prescription",
    "ProgramDetail": ".program_detail",
    "ProgramDetailCycle": ".program_detail_cycle",
    "ProgramDetailCycleWeeksItem": ".program_detail_cycle_weeks_item",
    "ProgramDetailDailyLookup": ".program_detail_daily_lookup",
    "ProgramDetailWeeklyLookup": ".program_detail_weekly_lookup",
    "ProgramListItem": ".program_list_item",
    "ProgramProgression": ".program_progression",
    "Progression": ".progression",
    "ProgressionHistoryEntry": ".progression_history_entry",
    "ProgressionType": ".progression_type",
    "RampSetScheme": ".ramp_set_scheme",
    "RampSetSchemeSetsItem": ".ramp_set_scheme_sets_item",
    "ResolveBatchResponse": ".resolve_batch_response",
    "ResolveBatchResponseResultsItem": ".resolve_batch_response_results_item",
    "ResolveBatchResponseResultsItemStatus": ".resolve_batch_response_results_item_status",
    "ResolvedPrescription": ".resolved_prescription",
    "ResolvedPrescriptionLift": ".resolved_prescription_lift",
    "SetScheme": ".set_scheme",
    "SetScheme_Fixed": ".set_scheme",
    "SetScheme_Ramp": ".set_scheme",
    "Week": ".week",
    "WeekWithDays": ".week_with_days",
    "WeekWithDaysDaysItem": ".week_with_days_days_item",
    "WeeklyLookup": ".weekly_lookup",
    "Workout": ".workout",
    "WorkoutExercisesItem": ".workout_exercises_item",
    "WorkoutExercisesItemLift": ".workout_exercises_item_lift",
    "WorkoutSession": ".workout_session",
    "WorkoutSessionDataResponse": ".workout_session_data_response",
    "WorkoutSessionListResponse": ".workout_session_list_response",
    "WorkoutSessionStatus": ".workout_session_status",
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
    "ConversionResult",
    "ConversionResultConvertedType",
    "ConversionResultOriginalType",
    "Cycle",
    "DailyLookup",
    "Day",
    "DayWithPrescriptions",
    "DayWithPrescriptionsPrescriptionsItem",
    "Enrollment",
    "EnrollmentProgram",
    "EnrollmentResponse",
    "EnrollmentResponseData",
    "EnrollmentResponseDataCurrentWorkoutSession",
    "EnrollmentResponseDataCurrentWorkoutSessionStatus",
    "EnrollmentResponseDataCycleStatus",
    "EnrollmentResponseDataEnrollmentStatus",
    "EnrollmentResponseDataProgram",
    "EnrollmentResponseDataState",
    "EnrollmentResponseDataWeekStatus",
    "EnrollmentState",
    "ErrorResponse",
    "FixedSetScheme",
    "GeneratedSet",
    "HealthResponse",
    "Lift",
    "LiftMax",
    "LiftMaxType",
    "LiftMaxWithWarnings",
    "LoadStrategy",
    "LoadStrategyMaxType",
    "LoadStrategyType",
    "ManualTriggerResponse",
    "ManualTriggerResponseResultsItem",
    "ManualTriggerResponseResultsItemResult",
    "PaginatedCycles",
    "PaginatedDailyLookups",
    "PaginatedDays",
    "PaginatedLiftMaxes",
    "PaginatedLifts",
    "PaginatedPrescriptions",
    "PaginatedPrograms",
    "PaginatedProgressionHistory",
    "PaginatedProgressions",
    "PaginatedWeeklyLookups",
    "PaginatedWeeks",
    "PaginationMeta",
    "Prescription",
    "ProgramDetail",
    "ProgramDetailCycle",
    "ProgramDetailCycleWeeksItem",
    "ProgramDetailDailyLookup",
    "ProgramDetailWeeklyLookup",
    "ProgramListItem",
    "ProgramProgression",
    "Progression",
    "ProgressionHistoryEntry",
    "ProgressionType",
    "RampSetScheme",
    "RampSetSchemeSetsItem",
    "ResolveBatchResponse",
    "ResolveBatchResponseResultsItem",
    "ResolveBatchResponseResultsItemStatus",
    "ResolvedPrescription",
    "ResolvedPrescriptionLift",
    "SetScheme",
    "SetScheme_Fixed",
    "SetScheme_Ramp",
    "Week",
    "WeekWithDays",
    "WeekWithDaysDaysItem",
    "WeeklyLookup",
    "Workout",
    "WorkoutExercisesItem",
    "WorkoutExercisesItemLift",
    "WorkoutSession",
    "WorkoutSessionDataResponse",
    "WorkoutSessionListResponse",
    "WorkoutSessionStatus",
]
