



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .barcode import Barcode, Barcode_Mpn1, Barcode_Oxide
    from .barcode_mpn1 import BarcodeMpn1
    from .barcode_oxide import BarcodeOxide
    from .component_firmware_hash_status import (
        ComponentFirmwareHashStatus,
        ComponentFirmwareHashStatus_HashInProgress,
        ComponentFirmwareHashStatus_HashNotCalculated,
        ComponentFirmwareHashStatus_Hashed,
    )
    from .component_firmware_hash_status_hash_in_progress import ComponentFirmwareHashStatusHashInProgress
    from .component_firmware_hash_status_hash_not_calculated import ComponentFirmwareHashStatusHashNotCalculated
    from .component_firmware_hash_status_hashed import ComponentFirmwareHashStatusHashed
    from .component_vpd import (
        ComponentVpd,
        ComponentVpd_Mpn1Barcode,
        ComponentVpd_OxideBarcode,
        ComponentVpd_Pmbus,
        ComponentVpd_SledFanTray,
        ComponentVpd_Tmp11X,
    )
    from .component_vpd_mpn1barcode import ComponentVpdMpn1Barcode
    from .component_vpd_oxide_barcode import ComponentVpdOxideBarcode
    from .component_vpd_pmbus import ComponentVpdPmbus
    from .component_vpd_sled_fan_tray import ComponentVpdSledFanTray
    from .component_vpd_tmp11x import ComponentVpdTmp11X
    from .duration import Duration
    from .ena import Ena
    from .ereport import Ereport
    from .ereporter_restart_uuid import EreporterRestartUuid
    from .ereports import Ereports
    from .error import Error
    from .get_cfpa_params import GetCfpaParams
    from .get_rot_boot_info_params import GetRotBootInfoParams
    from .host_phase2progress import HostPhase2Progress, HostPhase2Progress_Available, HostPhase2Progress_None
    from .host_phase2progress_available import HostPhase2ProgressAvailable
    from .host_phase2progress_none import HostPhase2ProgressNone
    from .host_phase2recovery_image_id import HostPhase2RecoveryImageId
    from .host_startup_options import HostStartupOptions
    from .ignition_command import IgnitionCommand
    from .link_status import LinkStatus, LinkStatus_Down, LinkStatus_Error, LinkStatus_Up
    from .link_status_down import LinkStatusDown
    from .link_status_error import LinkStatusError
    from .link_status_up import LinkStatusUp
    from .measurement_error_code import (
        MeasurementErrorCode,
        MeasurementErrorCode_DeviceError,
        MeasurementErrorCode_DeviceOff,
        MeasurementErrorCode_DeviceTimeout,
        MeasurementErrorCode_DeviceUnavailable,
        MeasurementErrorCode_InvalidSensor,
        MeasurementErrorCode_NoReading,
        MeasurementErrorCode_NotPresent,
    )
    from .measurement_error_code_device_error import MeasurementErrorCodeDeviceError
    from .measurement_error_code_device_off import MeasurementErrorCodeDeviceOff
    from .measurement_error_code_device_timeout import MeasurementErrorCodeDeviceTimeout
    from .measurement_error_code_device_unavailable import MeasurementErrorCodeDeviceUnavailable
    from .measurement_error_code_invalid_sensor import MeasurementErrorCodeInvalidSensor
    from .measurement_error_code_no_reading import MeasurementErrorCodeNoReading
    from .measurement_error_code_not_present import MeasurementErrorCodeNotPresent
    from .measurement_kind import (
        MeasurementKind,
        MeasurementKind_CpuTctl,
        MeasurementKind_Current,
        MeasurementKind_InputCurrent,
        MeasurementKind_InputVoltage,
        MeasurementKind_Power,
        MeasurementKind_Speed,
        MeasurementKind_Temperature,
        MeasurementKind_Voltage,
    )
    from .measurement_kind_cpu_tctl import MeasurementKindCpuTctl
    from .measurement_kind_current import MeasurementKindCurrent
    from .measurement_kind_input_current import MeasurementKindInputCurrent
    from .measurement_kind_input_voltage import MeasurementKindInputVoltage
    from .measurement_kind_power import MeasurementKindPower
    from .measurement_kind_speed import MeasurementKindSpeed
    from .measurement_kind_temperature import MeasurementKindTemperature
    from .measurement_kind_voltage import MeasurementKindVoltage
    from .mupdate_uuid import MupdateUuid
    from .oxide_barcode import OxideBarcode
    from .packet_count import PacketCount
    from .phy_status import PhyStatus
    from .phy_type import PhyType, PhyType_Vsc8504, PhyType_Vsc8522, PhyType_Vsc8552, PhyType_Vsc8562
    from .phy_type_vsc8504 import PhyTypeVsc8504
    from .phy_type_vsc8522 import PhyTypeVsc8522
    from .phy_type_vsc8552 import PhyTypeVsc8552
    from .phy_type_vsc8562 import PhyTypeVsc8562
    from .port_config import PortConfig
    from .port_counters import PortCounters
    from .port_dev import PortDev, PortDev_Dev10G, PortDev_Dev1G, PortDev_Dev2G5
    from .port_dev_dev10g import PortDevDev10G
    from .port_dev_dev1g import PortDevDev1G
    from .port_dev_dev2g5 import PortDevDev2G5
    from .port_mode import PortMode, PortMode_BaseKr, PortMode_Qsgmii, PortMode_Sfi, PortMode_Sgmii
    from .port_mode_base_kr import PortModeBaseKr
    from .port_mode_qsgmii import PortModeQsgmii
    from .port_mode_sfi import PortModeSfi
    from .port_mode_sgmii import PortModeSgmii
    from .port_serdes import PortSerdes, PortSerdes_Serdes10G, PortSerdes_Serdes1G, PortSerdes_Serdes6G
    from .port_serdes_serdes10g import PortSerdesSerdes10G
    from .port_serdes_serdes1g import PortSerdesSerdes1G
    from .port_serdes_serdes6g import PortSerdesSerdes6G
    from .port_status_error_code import PortStatusErrorCode, PortStatusErrorCode_Other, PortStatusErrorCode_Unconfigured
    from .port_status_error_code_other import PortStatusErrorCodeOther
    from .port_status_error_code_unconfigured import PortStatusErrorCodeUnconfigured
    from .power_state import PowerState
    from .rot_cfpa import RotCfpa
    from .rot_cfpa_slot import RotCfpaSlot, RotCfpaSlot_Active, RotCfpaSlot_Inactive, RotCfpaSlot_Scratch
    from .rot_cfpa_slot_active import RotCfpaSlotActive
    from .rot_cfpa_slot_inactive import RotCfpaSlotInactive
    from .rot_cfpa_slot_scratch import RotCfpaSlotScratch
    from .rot_cmpa import RotCmpa
    from .rot_image_error import RotImageError
    from .rot_slot import RotSlot, RotSlot_A, RotSlot_B
    from .rot_slot_a import RotSlotA
    from .rot_slot_b import RotSlotB
    from .rot_state import RotState, RotState_CommunicationFailed, RotState_V2, RotState_V3
    from .rot_state_communication_failed import RotStateCommunicationFailed
    from .rot_state_v2 import RotStateV2
    from .rot_state_v3 import RotStateV3
    from .sp_component_caboose import SpComponentCaboose
    from .sp_component_details import (
        SpComponentDetails,
        SpComponentDetails_Measurement,
        SpComponentDetails_MeasurementError,
        SpComponentDetails_PortStatus,
        SpComponentDetails_PortStatusError,
    )
    from .sp_component_details_measurement import SpComponentDetailsMeasurement
    from .sp_component_details_measurement_error import SpComponentDetailsMeasurementError
    from .sp_component_details_port_status import SpComponentDetailsPortStatus
    from .sp_component_details_port_status_error import SpComponentDetailsPortStatusError
    from .sp_component_firmware_slot import SpComponentFirmwareSlot
    from .sp_component_info import SpComponentInfo
    from .sp_component_list import SpComponentList
    from .sp_component_presence import SpComponentPresence
    from .sp_component_reset_error import (
        SpComponentResetError,
        SpComponentResetError_Other,
        SpComponentResetError_ResetSpOfLocalSled,
    )
    from .sp_component_reset_error_other import SpComponentResetErrorOther
    from .sp_component_reset_error_reset_sp_of_local_sled import SpComponentResetErrorResetSpOfLocalSled
    from .sp_identifier import SpIdentifier
    from .sp_ignition import SpIgnition, SpIgnition_No, SpIgnition_Yes
    from .sp_ignition_info import SpIgnitionInfo
    from .sp_ignition_no import SpIgnitionNo
    from .sp_ignition_system_type import (
        SpIgnitionSystemType,
        SpIgnitionSystemType_Cosmo,
        SpIgnitionSystemType_Gimlet,
        SpIgnitionSystemType_Psc,
        SpIgnitionSystemType_Sidecar,
        SpIgnitionSystemType_Unknown,
    )
    from .sp_ignition_system_type_cosmo import SpIgnitionSystemTypeCosmo
    from .sp_ignition_system_type_gimlet import SpIgnitionSystemTypeGimlet
    from .sp_ignition_system_type_psc import SpIgnitionSystemTypePsc
    from .sp_ignition_system_type_sidecar import SpIgnitionSystemTypeSidecar
    from .sp_ignition_system_type_unknown import SpIgnitionSystemTypeUnknown
    from .sp_ignition_yes import SpIgnitionYes
    from .sp_sensor_reading import SpSensorReading
    from .sp_sensor_reading_result import (
        SpSensorReadingResult,
        SpSensorReadingResult_DeviceError,
        SpSensorReadingResult_DeviceNotPresent,
        SpSensorReadingResult_DeviceOff,
        SpSensorReadingResult_DeviceTimeout,
        SpSensorReadingResult_DeviceUnavailable,
        SpSensorReadingResult_Success,
    )
    from .sp_sensor_reading_result_device_error import SpSensorReadingResultDeviceError
    from .sp_sensor_reading_result_device_not_present import SpSensorReadingResultDeviceNotPresent
    from .sp_sensor_reading_result_device_off import SpSensorReadingResultDeviceOff
    from .sp_sensor_reading_result_device_timeout import SpSensorReadingResultDeviceTimeout
    from .sp_sensor_reading_result_device_unavailable import SpSensorReadingResultDeviceUnavailable
    from .sp_sensor_reading_result_success import SpSensorReadingResultSuccess
    from .sp_state import SpState
    from .sp_type import SpType
    from .sp_update_status import (
        SpUpdateStatus,
        SpUpdateStatus_Aborted,
        SpUpdateStatus_Complete,
        SpUpdateStatus_Failed,
        SpUpdateStatus_InProgress,
        SpUpdateStatus_None,
        SpUpdateStatus_Preparing,
        SpUpdateStatus_RotError,
    )
    from .sp_update_status_aborted import SpUpdateStatusAborted
    from .sp_update_status_complete import SpUpdateStatusComplete
    from .sp_update_status_failed import SpUpdateStatusFailed
    from .sp_update_status_in_progress import SpUpdateStatusInProgress
    from .sp_update_status_none import SpUpdateStatusNone
    from .sp_update_status_preparing import SpUpdateStatusPreparing
    from .sp_update_status_rot_error import SpUpdateStatusRotError
    from .speed import Speed, Speed_Speed100M, Speed_Speed10G, Speed_Speed1G
    from .speed_speed100m import SpeedSpeed100M
    from .speed_speed10g import SpeedSpeed10G
    from .speed_speed1g import SpeedSpeed1G
    from .task_dump import TaskDump
    from .update_preparation_progress import UpdatePreparationProgress
_dynamic_imports: typing.Dict[str, str] = {
    "Barcode": ".barcode",
    "BarcodeMpn1": ".barcode_mpn1",
    "BarcodeOxide": ".barcode_oxide",
    "Barcode_Mpn1": ".barcode",
    "Barcode_Oxide": ".barcode",
    "ComponentFirmwareHashStatus": ".component_firmware_hash_status",
    "ComponentFirmwareHashStatusHashInProgress": ".component_firmware_hash_status_hash_in_progress",
    "ComponentFirmwareHashStatusHashNotCalculated": ".component_firmware_hash_status_hash_not_calculated",
    "ComponentFirmwareHashStatusHashed": ".component_firmware_hash_status_hashed",
    "ComponentFirmwareHashStatus_HashInProgress": ".component_firmware_hash_status",
    "ComponentFirmwareHashStatus_HashNotCalculated": ".component_firmware_hash_status",
    "ComponentFirmwareHashStatus_Hashed": ".component_firmware_hash_status",
    "ComponentVpd": ".component_vpd",
    "ComponentVpdMpn1Barcode": ".component_vpd_mpn1barcode",
    "ComponentVpdOxideBarcode": ".component_vpd_oxide_barcode",
    "ComponentVpdPmbus": ".component_vpd_pmbus",
    "ComponentVpdSledFanTray": ".component_vpd_sled_fan_tray",
    "ComponentVpdTmp11X": ".component_vpd_tmp11x",
    "ComponentVpd_Mpn1Barcode": ".component_vpd",
    "ComponentVpd_OxideBarcode": ".component_vpd",
    "ComponentVpd_Pmbus": ".component_vpd",
    "ComponentVpd_SledFanTray": ".component_vpd",
    "ComponentVpd_Tmp11X": ".component_vpd",
    "Duration": ".duration",
    "Ena": ".ena",
    "Ereport": ".ereport",
    "EreporterRestartUuid": ".ereporter_restart_uuid",
    "Ereports": ".ereports",
    "Error": ".error",
    "GetCfpaParams": ".get_cfpa_params",
    "GetRotBootInfoParams": ".get_rot_boot_info_params",
    "HostPhase2Progress": ".host_phase2progress",
    "HostPhase2ProgressAvailable": ".host_phase2progress_available",
    "HostPhase2ProgressNone": ".host_phase2progress_none",
    "HostPhase2Progress_Available": ".host_phase2progress",
    "HostPhase2Progress_None": ".host_phase2progress",
    "HostPhase2RecoveryImageId": ".host_phase2recovery_image_id",
    "HostStartupOptions": ".host_startup_options",
    "IgnitionCommand": ".ignition_command",
    "LinkStatus": ".link_status",
    "LinkStatusDown": ".link_status_down",
    "LinkStatusError": ".link_status_error",
    "LinkStatusUp": ".link_status_up",
    "LinkStatus_Down": ".link_status",
    "LinkStatus_Error": ".link_status",
    "LinkStatus_Up": ".link_status",
    "MeasurementErrorCode": ".measurement_error_code",
    "MeasurementErrorCodeDeviceError": ".measurement_error_code_device_error",
    "MeasurementErrorCodeDeviceOff": ".measurement_error_code_device_off",
    "MeasurementErrorCodeDeviceTimeout": ".measurement_error_code_device_timeout",
    "MeasurementErrorCodeDeviceUnavailable": ".measurement_error_code_device_unavailable",
    "MeasurementErrorCodeInvalidSensor": ".measurement_error_code_invalid_sensor",
    "MeasurementErrorCodeNoReading": ".measurement_error_code_no_reading",
    "MeasurementErrorCodeNotPresent": ".measurement_error_code_not_present",
    "MeasurementErrorCode_DeviceError": ".measurement_error_code",
    "MeasurementErrorCode_DeviceOff": ".measurement_error_code",
    "MeasurementErrorCode_DeviceTimeout": ".measurement_error_code",
    "MeasurementErrorCode_DeviceUnavailable": ".measurement_error_code",
    "MeasurementErrorCode_InvalidSensor": ".measurement_error_code",
    "MeasurementErrorCode_NoReading": ".measurement_error_code",
    "MeasurementErrorCode_NotPresent": ".measurement_error_code",
    "MeasurementKind": ".measurement_kind",
    "MeasurementKindCpuTctl": ".measurement_kind_cpu_tctl",
    "MeasurementKindCurrent": ".measurement_kind_current",
    "MeasurementKindInputCurrent": ".measurement_kind_input_current",
    "MeasurementKindInputVoltage": ".measurement_kind_input_voltage",
    "MeasurementKindPower": ".measurement_kind_power",
    "MeasurementKindSpeed": ".measurement_kind_speed",
    "MeasurementKindTemperature": ".measurement_kind_temperature",
    "MeasurementKindVoltage": ".measurement_kind_voltage",
    "MeasurementKind_CpuTctl": ".measurement_kind",
    "MeasurementKind_Current": ".measurement_kind",
    "MeasurementKind_InputCurrent": ".measurement_kind",
    "MeasurementKind_InputVoltage": ".measurement_kind",
    "MeasurementKind_Power": ".measurement_kind",
    "MeasurementKind_Speed": ".measurement_kind",
    "MeasurementKind_Temperature": ".measurement_kind",
    "MeasurementKind_Voltage": ".measurement_kind",
    "MupdateUuid": ".mupdate_uuid",
    "OxideBarcode": ".oxide_barcode",
    "PacketCount": ".packet_count",
    "PhyStatus": ".phy_status",
    "PhyType": ".phy_type",
    "PhyTypeVsc8504": ".phy_type_vsc8504",
    "PhyTypeVsc8522": ".phy_type_vsc8522",
    "PhyTypeVsc8552": ".phy_type_vsc8552",
    "PhyTypeVsc8562": ".phy_type_vsc8562",
    "PhyType_Vsc8504": ".phy_type",
    "PhyType_Vsc8522": ".phy_type",
    "PhyType_Vsc8552": ".phy_type",
    "PhyType_Vsc8562": ".phy_type",
    "PortConfig": ".port_config",
    "PortCounters": ".port_counters",
    "PortDev": ".port_dev",
    "PortDevDev10G": ".port_dev_dev10g",
    "PortDevDev1G": ".port_dev_dev1g",
    "PortDevDev2G5": ".port_dev_dev2g5",
    "PortDev_Dev10G": ".port_dev",
    "PortDev_Dev1G": ".port_dev",
    "PortDev_Dev2G5": ".port_dev",
    "PortMode": ".port_mode",
    "PortModeBaseKr": ".port_mode_base_kr",
    "PortModeQsgmii": ".port_mode_qsgmii",
    "PortModeSfi": ".port_mode_sfi",
    "PortModeSgmii": ".port_mode_sgmii",
    "PortMode_BaseKr": ".port_mode",
    "PortMode_Qsgmii": ".port_mode",
    "PortMode_Sfi": ".port_mode",
    "PortMode_Sgmii": ".port_mode",
    "PortSerdes": ".port_serdes",
    "PortSerdesSerdes10G": ".port_serdes_serdes10g",
    "PortSerdesSerdes1G": ".port_serdes_serdes1g",
    "PortSerdesSerdes6G": ".port_serdes_serdes6g",
    "PortSerdes_Serdes10G": ".port_serdes",
    "PortSerdes_Serdes1G": ".port_serdes",
    "PortSerdes_Serdes6G": ".port_serdes",
    "PortStatusErrorCode": ".port_status_error_code",
    "PortStatusErrorCodeOther": ".port_status_error_code_other",
    "PortStatusErrorCodeUnconfigured": ".port_status_error_code_unconfigured",
    "PortStatusErrorCode_Other": ".port_status_error_code",
    "PortStatusErrorCode_Unconfigured": ".port_status_error_code",
    "PowerState": ".power_state",
    "RotCfpa": ".rot_cfpa",
    "RotCfpaSlot": ".rot_cfpa_slot",
    "RotCfpaSlotActive": ".rot_cfpa_slot_active",
    "RotCfpaSlotInactive": ".rot_cfpa_slot_inactive",
    "RotCfpaSlotScratch": ".rot_cfpa_slot_scratch",
    "RotCfpaSlot_Active": ".rot_cfpa_slot",
    "RotCfpaSlot_Inactive": ".rot_cfpa_slot",
    "RotCfpaSlot_Scratch": ".rot_cfpa_slot",
    "RotCmpa": ".rot_cmpa",
    "RotImageError": ".rot_image_error",
    "RotSlot": ".rot_slot",
    "RotSlotA": ".rot_slot_a",
    "RotSlotB": ".rot_slot_b",
    "RotSlot_A": ".rot_slot",
    "RotSlot_B": ".rot_slot",
    "RotState": ".rot_state",
    "RotStateCommunicationFailed": ".rot_state_communication_failed",
    "RotStateV2": ".rot_state_v2",
    "RotStateV3": ".rot_state_v3",
    "RotState_CommunicationFailed": ".rot_state",
    "RotState_V2": ".rot_state",
    "RotState_V3": ".rot_state",
    "SpComponentCaboose": ".sp_component_caboose",
    "SpComponentDetails": ".sp_component_details",
    "SpComponentDetailsMeasurement": ".sp_component_details_measurement",
    "SpComponentDetailsMeasurementError": ".sp_component_details_measurement_error",
    "SpComponentDetailsPortStatus": ".sp_component_details_port_status",
    "SpComponentDetailsPortStatusError": ".sp_component_details_port_status_error",
    "SpComponentDetails_Measurement": ".sp_component_details",
    "SpComponentDetails_MeasurementError": ".sp_component_details",
    "SpComponentDetails_PortStatus": ".sp_component_details",
    "SpComponentDetails_PortStatusError": ".sp_component_details",
    "SpComponentFirmwareSlot": ".sp_component_firmware_slot",
    "SpComponentInfo": ".sp_component_info",
    "SpComponentList": ".sp_component_list",
    "SpComponentPresence": ".sp_component_presence",
    "SpComponentResetError": ".sp_component_reset_error",
    "SpComponentResetErrorOther": ".sp_component_reset_error_other",
    "SpComponentResetErrorResetSpOfLocalSled": ".sp_component_reset_error_reset_sp_of_local_sled",
    "SpComponentResetError_Other": ".sp_component_reset_error",
    "SpComponentResetError_ResetSpOfLocalSled": ".sp_component_reset_error",
    "SpIdentifier": ".sp_identifier",
    "SpIgnition": ".sp_ignition",
    "SpIgnitionInfo": ".sp_ignition_info",
    "SpIgnitionNo": ".sp_ignition_no",
    "SpIgnitionSystemType": ".sp_ignition_system_type",
    "SpIgnitionSystemTypeCosmo": ".sp_ignition_system_type_cosmo",
    "SpIgnitionSystemTypeGimlet": ".sp_ignition_system_type_gimlet",
    "SpIgnitionSystemTypePsc": ".sp_ignition_system_type_psc",
    "SpIgnitionSystemTypeSidecar": ".sp_ignition_system_type_sidecar",
    "SpIgnitionSystemTypeUnknown": ".sp_ignition_system_type_unknown",
    "SpIgnitionSystemType_Cosmo": ".sp_ignition_system_type",
    "SpIgnitionSystemType_Gimlet": ".sp_ignition_system_type",
    "SpIgnitionSystemType_Psc": ".sp_ignition_system_type",
    "SpIgnitionSystemType_Sidecar": ".sp_ignition_system_type",
    "SpIgnitionSystemType_Unknown": ".sp_ignition_system_type",
    "SpIgnitionYes": ".sp_ignition_yes",
    "SpIgnition_No": ".sp_ignition",
    "SpIgnition_Yes": ".sp_ignition",
    "SpSensorReading": ".sp_sensor_reading",
    "SpSensorReadingResult": ".sp_sensor_reading_result",
    "SpSensorReadingResultDeviceError": ".sp_sensor_reading_result_device_error",
    "SpSensorReadingResultDeviceNotPresent": ".sp_sensor_reading_result_device_not_present",
    "SpSensorReadingResultDeviceOff": ".sp_sensor_reading_result_device_off",
    "SpSensorReadingResultDeviceTimeout": ".sp_sensor_reading_result_device_timeout",
    "SpSensorReadingResultDeviceUnavailable": ".sp_sensor_reading_result_device_unavailable",
    "SpSensorReadingResultSuccess": ".sp_sensor_reading_result_success",
    "SpSensorReadingResult_DeviceError": ".sp_sensor_reading_result",
    "SpSensorReadingResult_DeviceNotPresent": ".sp_sensor_reading_result",
    "SpSensorReadingResult_DeviceOff": ".sp_sensor_reading_result",
    "SpSensorReadingResult_DeviceTimeout": ".sp_sensor_reading_result",
    "SpSensorReadingResult_DeviceUnavailable": ".sp_sensor_reading_result",
    "SpSensorReadingResult_Success": ".sp_sensor_reading_result",
    "SpState": ".sp_state",
    "SpType": ".sp_type",
    "SpUpdateStatus": ".sp_update_status",
    "SpUpdateStatusAborted": ".sp_update_status_aborted",
    "SpUpdateStatusComplete": ".sp_update_status_complete",
    "SpUpdateStatusFailed": ".sp_update_status_failed",
    "SpUpdateStatusInProgress": ".sp_update_status_in_progress",
    "SpUpdateStatusNone": ".sp_update_status_none",
    "SpUpdateStatusPreparing": ".sp_update_status_preparing",
    "SpUpdateStatusRotError": ".sp_update_status_rot_error",
    "SpUpdateStatus_Aborted": ".sp_update_status",
    "SpUpdateStatus_Complete": ".sp_update_status",
    "SpUpdateStatus_Failed": ".sp_update_status",
    "SpUpdateStatus_InProgress": ".sp_update_status",
    "SpUpdateStatus_None": ".sp_update_status",
    "SpUpdateStatus_Preparing": ".sp_update_status",
    "SpUpdateStatus_RotError": ".sp_update_status",
    "Speed": ".speed",
    "SpeedSpeed100M": ".speed_speed100m",
    "SpeedSpeed10G": ".speed_speed10g",
    "SpeedSpeed1G": ".speed_speed1g",
    "Speed_Speed100M": ".speed",
    "Speed_Speed10G": ".speed",
    "Speed_Speed1G": ".speed",
    "TaskDump": ".task_dump",
    "UpdatePreparationProgress": ".update_preparation_progress",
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
    "Barcode",
    "BarcodeMpn1",
    "BarcodeOxide",
    "Barcode_Mpn1",
    "Barcode_Oxide",
    "ComponentFirmwareHashStatus",
    "ComponentFirmwareHashStatusHashInProgress",
    "ComponentFirmwareHashStatusHashNotCalculated",
    "ComponentFirmwareHashStatusHashed",
    "ComponentFirmwareHashStatus_HashInProgress",
    "ComponentFirmwareHashStatus_HashNotCalculated",
    "ComponentFirmwareHashStatus_Hashed",
    "ComponentVpd",
    "ComponentVpdMpn1Barcode",
    "ComponentVpdOxideBarcode",
    "ComponentVpdPmbus",
    "ComponentVpdSledFanTray",
    "ComponentVpdTmp11X",
    "ComponentVpd_Mpn1Barcode",
    "ComponentVpd_OxideBarcode",
    "ComponentVpd_Pmbus",
    "ComponentVpd_SledFanTray",
    "ComponentVpd_Tmp11X",
    "Duration",
    "Ena",
    "Ereport",
    "EreporterRestartUuid",
    "Ereports",
    "Error",
    "GetCfpaParams",
    "GetRotBootInfoParams",
    "HostPhase2Progress",
    "HostPhase2ProgressAvailable",
    "HostPhase2ProgressNone",
    "HostPhase2Progress_Available",
    "HostPhase2Progress_None",
    "HostPhase2RecoveryImageId",
    "HostStartupOptions",
    "IgnitionCommand",
    "LinkStatus",
    "LinkStatusDown",
    "LinkStatusError",
    "LinkStatusUp",
    "LinkStatus_Down",
    "LinkStatus_Error",
    "LinkStatus_Up",
    "MeasurementErrorCode",
    "MeasurementErrorCodeDeviceError",
    "MeasurementErrorCodeDeviceOff",
    "MeasurementErrorCodeDeviceTimeout",
    "MeasurementErrorCodeDeviceUnavailable",
    "MeasurementErrorCodeInvalidSensor",
    "MeasurementErrorCodeNoReading",
    "MeasurementErrorCodeNotPresent",
    "MeasurementErrorCode_DeviceError",
    "MeasurementErrorCode_DeviceOff",
    "MeasurementErrorCode_DeviceTimeout",
    "MeasurementErrorCode_DeviceUnavailable",
    "MeasurementErrorCode_InvalidSensor",
    "MeasurementErrorCode_NoReading",
    "MeasurementErrorCode_NotPresent",
    "MeasurementKind",
    "MeasurementKindCpuTctl",
    "MeasurementKindCurrent",
    "MeasurementKindInputCurrent",
    "MeasurementKindInputVoltage",
    "MeasurementKindPower",
    "MeasurementKindSpeed",
    "MeasurementKindTemperature",
    "MeasurementKindVoltage",
    "MeasurementKind_CpuTctl",
    "MeasurementKind_Current",
    "MeasurementKind_InputCurrent",
    "MeasurementKind_InputVoltage",
    "MeasurementKind_Power",
    "MeasurementKind_Speed",
    "MeasurementKind_Temperature",
    "MeasurementKind_Voltage",
    "MupdateUuid",
    "OxideBarcode",
    "PacketCount",
    "PhyStatus",
    "PhyType",
    "PhyTypeVsc8504",
    "PhyTypeVsc8522",
    "PhyTypeVsc8552",
    "PhyTypeVsc8562",
    "PhyType_Vsc8504",
    "PhyType_Vsc8522",
    "PhyType_Vsc8552",
    "PhyType_Vsc8562",
    "PortConfig",
    "PortCounters",
    "PortDev",
    "PortDevDev10G",
    "PortDevDev1G",
    "PortDevDev2G5",
    "PortDev_Dev10G",
    "PortDev_Dev1G",
    "PortDev_Dev2G5",
    "PortMode",
    "PortModeBaseKr",
    "PortModeQsgmii",
    "PortModeSfi",
    "PortModeSgmii",
    "PortMode_BaseKr",
    "PortMode_Qsgmii",
    "PortMode_Sfi",
    "PortMode_Sgmii",
    "PortSerdes",
    "PortSerdesSerdes10G",
    "PortSerdesSerdes1G",
    "PortSerdesSerdes6G",
    "PortSerdes_Serdes10G",
    "PortSerdes_Serdes1G",
    "PortSerdes_Serdes6G",
    "PortStatusErrorCode",
    "PortStatusErrorCodeOther",
    "PortStatusErrorCodeUnconfigured",
    "PortStatusErrorCode_Other",
    "PortStatusErrorCode_Unconfigured",
    "PowerState",
    "RotCfpa",
    "RotCfpaSlot",
    "RotCfpaSlotActive",
    "RotCfpaSlotInactive",
    "RotCfpaSlotScratch",
    "RotCfpaSlot_Active",
    "RotCfpaSlot_Inactive",
    "RotCfpaSlot_Scratch",
    "RotCmpa",
    "RotImageError",
    "RotSlot",
    "RotSlotA",
    "RotSlotB",
    "RotSlot_A",
    "RotSlot_B",
    "RotState",
    "RotStateCommunicationFailed",
    "RotStateV2",
    "RotStateV3",
    "RotState_CommunicationFailed",
    "RotState_V2",
    "RotState_V3",
    "SpComponentCaboose",
    "SpComponentDetails",
    "SpComponentDetailsMeasurement",
    "SpComponentDetailsMeasurementError",
    "SpComponentDetailsPortStatus",
    "SpComponentDetailsPortStatusError",
    "SpComponentDetails_Measurement",
    "SpComponentDetails_MeasurementError",
    "SpComponentDetails_PortStatus",
    "SpComponentDetails_PortStatusError",
    "SpComponentFirmwareSlot",
    "SpComponentInfo",
    "SpComponentList",
    "SpComponentPresence",
    "SpComponentResetError",
    "SpComponentResetErrorOther",
    "SpComponentResetErrorResetSpOfLocalSled",
    "SpComponentResetError_Other",
    "SpComponentResetError_ResetSpOfLocalSled",
    "SpIdentifier",
    "SpIgnition",
    "SpIgnitionInfo",
    "SpIgnitionNo",
    "SpIgnitionSystemType",
    "SpIgnitionSystemTypeCosmo",
    "SpIgnitionSystemTypeGimlet",
    "SpIgnitionSystemTypePsc",
    "SpIgnitionSystemTypeSidecar",
    "SpIgnitionSystemTypeUnknown",
    "SpIgnitionSystemType_Cosmo",
    "SpIgnitionSystemType_Gimlet",
    "SpIgnitionSystemType_Psc",
    "SpIgnitionSystemType_Sidecar",
    "SpIgnitionSystemType_Unknown",
    "SpIgnitionYes",
    "SpIgnition_No",
    "SpIgnition_Yes",
    "SpSensorReading",
    "SpSensorReadingResult",
    "SpSensorReadingResultDeviceError",
    "SpSensorReadingResultDeviceNotPresent",
    "SpSensorReadingResultDeviceOff",
    "SpSensorReadingResultDeviceTimeout",
    "SpSensorReadingResultDeviceUnavailable",
    "SpSensorReadingResultSuccess",
    "SpSensorReadingResult_DeviceError",
    "SpSensorReadingResult_DeviceNotPresent",
    "SpSensorReadingResult_DeviceOff",
    "SpSensorReadingResult_DeviceTimeout",
    "SpSensorReadingResult_DeviceUnavailable",
    "SpSensorReadingResult_Success",
    "SpState",
    "SpType",
    "SpUpdateStatus",
    "SpUpdateStatusAborted",
    "SpUpdateStatusComplete",
    "SpUpdateStatusFailed",
    "SpUpdateStatusInProgress",
    "SpUpdateStatusNone",
    "SpUpdateStatusPreparing",
    "SpUpdateStatusRotError",
    "SpUpdateStatus_Aborted",
    "SpUpdateStatus_Complete",
    "SpUpdateStatus_Failed",
    "SpUpdateStatus_InProgress",
    "SpUpdateStatus_None",
    "SpUpdateStatus_Preparing",
    "SpUpdateStatus_RotError",
    "Speed",
    "SpeedSpeed100M",
    "SpeedSpeed10G",
    "SpeedSpeed1G",
    "Speed_Speed100M",
    "Speed_Speed10G",
    "Speed_Speed1G",
    "TaskDump",
    "UpdatePreparationProgress",
]
