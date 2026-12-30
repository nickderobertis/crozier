



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .alarm_actions import AlarmActions
    from .calibration_range import CalibrationRange
    from .device_configuration import DeviceConfiguration
    from .device_details import DeviceDetails
    from .device_details_lens import DeviceDetailsLens
    from .device_focus_read import DeviceFocusRead
    from .device_focus_read_autofocus import DeviceFocusReadAutofocus
    from .device_focus_update import DeviceFocusUpdate
    from .device_focus_update_autofocus import DeviceFocusUpdateAutofocus
    from .device_focus_update_autofocus_autofocus import DeviceFocusUpdateAutofocusAutofocus
    from .device_focus_update_autofocus_autofocus_x1 import DeviceFocusUpdateAutofocusAutofocusX1
    from .device_focus_update_distance import DeviceFocusUpdateDistance
    from .device_focus_update_position import DeviceFocusUpdatePosition
    from .device_limits import DeviceLimits
    from .device_limits_colorization_mode_item import DeviceLimitsColorizationModeItem
    from .device_limits_geometry import DeviceLimitsGeometry
    from .device_nuc import DeviceNuc
    from .digin_alarm import DiginAlarm
    from .digital_output import DigitalOutput
    from .digital_output_state import DigitalOutputState
    from .function_box import FunctionBox
    from .function_delta import FunctionDelta
    from .function_delta_res0 import FunctionDeltaRes0
    from .function_delta_res1 import FunctionDeltaRes1
    from .function_delta_type0 import FunctionDeltaType0
    from .function_delta_type1 import FunctionDeltaType1
    from .function_delta_value_valid import FunctionDeltaValueValid
    from .function_line import FunctionLine
    from .function_line_avg_valid import FunctionLineAvgValid
    from .function_line_max_valid import FunctionLineMaxValid
    from .function_line_min_valid import FunctionLineMinValid
    from .function_line_temp_valid import FunctionLineTempValid
    from .function_parameters import FunctionParameters
    from .function_polyline import FunctionPolyline
    from .function_polyline_avg_valid import FunctionPolylineAvgValid
    from .function_polyline_max_valid import FunctionPolylineMaxValid
    from .function_polyline_min_valid import FunctionPolylineMinValid
    from .function_polyline_temp_valid import FunctionPolylineTempValid
    from .function_ref_temp import FunctionRefTemp
    from .function_ref_temp_value_valid import FunctionRefTempValueValid
    from .function_spot import FunctionSpot
    from .function_spot_value_valid import FunctionSpotValueValid
    from .image_state import ImageState
    from .image_state_stream import ImageStateStream
    from .measure_function_alarm import MeasureFunctionAlarm
    from .measure_function_alarm_condition import MeasureFunctionAlarmCondition
    from .measure_function_alarm_measure_func_res import MeasureFunctionAlarmMeasureFuncRes
    from .measure_function_alarm_measure_func_type import MeasureFunctionAlarmMeasureFuncType
    from .regional_limits import RegionalLimits
    from .regional_time import RegionalTime
    from .regional_units import RegionalUnits
    from .regional_units_distance import RegionalUnitsDistance
    from .regional_units_temperature import RegionalUnitsTemperature
    from .screening_configuration import ScreeningConfiguration
    from .screening_configuration_limits import ScreeningConfigurationLimits
    from .screening_operator_configuration import ScreeningOperatorConfiguration
    from .screening_operator_configuration_actions import ScreeningOperatorConfigurationActions
    from .screening_operator_configuration_silhouette import ScreeningOperatorConfigurationSilhouette
    from .screening_operator_state import ScreeningOperatorState
    from .temp_sens_alarm import TempSensAlarm
    from .temp_sens_alarm_condition import TempSensAlarmCondition
_dynamic_imports: typing.Dict[str, str] = {
    "AlarmActions": ".alarm_actions",
    "CalibrationRange": ".calibration_range",
    "DeviceConfiguration": ".device_configuration",
    "DeviceDetails": ".device_details",
    "DeviceDetailsLens": ".device_details_lens",
    "DeviceFocusRead": ".device_focus_read",
    "DeviceFocusReadAutofocus": ".device_focus_read_autofocus",
    "DeviceFocusUpdate": ".device_focus_update",
    "DeviceFocusUpdateAutofocus": ".device_focus_update_autofocus",
    "DeviceFocusUpdateAutofocusAutofocus": ".device_focus_update_autofocus_autofocus",
    "DeviceFocusUpdateAutofocusAutofocusX1": ".device_focus_update_autofocus_autofocus_x1",
    "DeviceFocusUpdateDistance": ".device_focus_update_distance",
    "DeviceFocusUpdatePosition": ".device_focus_update_position",
    "DeviceLimits": ".device_limits",
    "DeviceLimitsColorizationModeItem": ".device_limits_colorization_mode_item",
    "DeviceLimitsGeometry": ".device_limits_geometry",
    "DeviceNuc": ".device_nuc",
    "DiginAlarm": ".digin_alarm",
    "DigitalOutput": ".digital_output",
    "DigitalOutputState": ".digital_output_state",
    "FunctionBox": ".function_box",
    "FunctionDelta": ".function_delta",
    "FunctionDeltaRes0": ".function_delta_res0",
    "FunctionDeltaRes1": ".function_delta_res1",
    "FunctionDeltaType0": ".function_delta_type0",
    "FunctionDeltaType1": ".function_delta_type1",
    "FunctionDeltaValueValid": ".function_delta_value_valid",
    "FunctionLine": ".function_line",
    "FunctionLineAvgValid": ".function_line_avg_valid",
    "FunctionLineMaxValid": ".function_line_max_valid",
    "FunctionLineMinValid": ".function_line_min_valid",
    "FunctionLineTempValid": ".function_line_temp_valid",
    "FunctionParameters": ".function_parameters",
    "FunctionPolyline": ".function_polyline",
    "FunctionPolylineAvgValid": ".function_polyline_avg_valid",
    "FunctionPolylineMaxValid": ".function_polyline_max_valid",
    "FunctionPolylineMinValid": ".function_polyline_min_valid",
    "FunctionPolylineTempValid": ".function_polyline_temp_valid",
    "FunctionRefTemp": ".function_ref_temp",
    "FunctionRefTempValueValid": ".function_ref_temp_value_valid",
    "FunctionSpot": ".function_spot",
    "FunctionSpotValueValid": ".function_spot_value_valid",
    "ImageState": ".image_state",
    "ImageStateStream": ".image_state_stream",
    "MeasureFunctionAlarm": ".measure_function_alarm",
    "MeasureFunctionAlarmCondition": ".measure_function_alarm_condition",
    "MeasureFunctionAlarmMeasureFuncRes": ".measure_function_alarm_measure_func_res",
    "MeasureFunctionAlarmMeasureFuncType": ".measure_function_alarm_measure_func_type",
    "RegionalLimits": ".regional_limits",
    "RegionalTime": ".regional_time",
    "RegionalUnits": ".regional_units",
    "RegionalUnitsDistance": ".regional_units_distance",
    "RegionalUnitsTemperature": ".regional_units_temperature",
    "ScreeningConfiguration": ".screening_configuration",
    "ScreeningConfigurationLimits": ".screening_configuration_limits",
    "ScreeningOperatorConfiguration": ".screening_operator_configuration",
    "ScreeningOperatorConfigurationActions": ".screening_operator_configuration_actions",
    "ScreeningOperatorConfigurationSilhouette": ".screening_operator_configuration_silhouette",
    "ScreeningOperatorState": ".screening_operator_state",
    "TempSensAlarm": ".temp_sens_alarm",
    "TempSensAlarmCondition": ".temp_sens_alarm_condition",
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
    "AlarmActions",
    "CalibrationRange",
    "DeviceConfiguration",
    "DeviceDetails",
    "DeviceDetailsLens",
    "DeviceFocusRead",
    "DeviceFocusReadAutofocus",
    "DeviceFocusUpdate",
    "DeviceFocusUpdateAutofocus",
    "DeviceFocusUpdateAutofocusAutofocus",
    "DeviceFocusUpdateAutofocusAutofocusX1",
    "DeviceFocusUpdateDistance",
    "DeviceFocusUpdatePosition",
    "DeviceLimits",
    "DeviceLimitsColorizationModeItem",
    "DeviceLimitsGeometry",
    "DeviceNuc",
    "DiginAlarm",
    "DigitalOutput",
    "DigitalOutputState",
    "FunctionBox",
    "FunctionDelta",
    "FunctionDeltaRes0",
    "FunctionDeltaRes1",
    "FunctionDeltaType0",
    "FunctionDeltaType1",
    "FunctionDeltaValueValid",
    "FunctionLine",
    "FunctionLineAvgValid",
    "FunctionLineMaxValid",
    "FunctionLineMinValid",
    "FunctionLineTempValid",
    "FunctionParameters",
    "FunctionPolyline",
    "FunctionPolylineAvgValid",
    "FunctionPolylineMaxValid",
    "FunctionPolylineMinValid",
    "FunctionPolylineTempValid",
    "FunctionRefTemp",
    "FunctionRefTempValueValid",
    "FunctionSpot",
    "FunctionSpotValueValid",
    "ImageState",
    "ImageStateStream",
    "MeasureFunctionAlarm",
    "MeasureFunctionAlarmCondition",
    "MeasureFunctionAlarmMeasureFuncRes",
    "MeasureFunctionAlarmMeasureFuncType",
    "RegionalLimits",
    "RegionalTime",
    "RegionalUnits",
    "RegionalUnitsDistance",
    "RegionalUnitsTemperature",
    "ScreeningConfiguration",
    "ScreeningConfigurationLimits",
    "ScreeningOperatorConfiguration",
    "ScreeningOperatorConfigurationActions",
    "ScreeningOperatorConfigurationSilhouette",
    "ScreeningOperatorState",
    "TempSensAlarm",
    "TempSensAlarmCondition",
]
