

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_debtor_indicators_device_information_battery_status import AeDebtorIndicatorsDeviceInformationBatteryStatus
from .ae_debtor_indicators_device_information_binding_status import AeDebtorIndicatorsDeviceInformationBindingStatus
from .ae_debtor_indicators_device_information_connection_type import AeDebtorIndicatorsDeviceInformationConnectionType
from .ae_debtor_indicators_device_information_device_environment_context_item import (
    AeDebtorIndicatorsDeviceInformationDeviceEnvironmentContextItem,
)
from .ae_debtor_indicators_device_information_device_manufacturer import (
    AeDebtorIndicatorsDeviceInformationDeviceManufacturer,
)
from .ae_debtor_indicators_device_information_device_type import AeDebtorIndicatorsDeviceInformationDeviceType
from .ae_debtor_indicators_device_information_motion_sensors import AeDebtorIndicatorsDeviceInformationMotionSensors
from .ae_debtor_indicators_device_information_screen_information import (
    AeDebtorIndicatorsDeviceInformationScreenInformation,
)
from .ae_debtor_indicators_device_information_touch_support import AeDebtorIndicatorsDeviceInformationTouchSupport


class AeDebtorIndicatorsDeviceInformation(UniversalBaseModel):
    """
    Detailed device information
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DeviceId"),
        pydantic.Field(alias="DeviceId", description="IMEISV number of the connected electronic device"),
    ] = None
    """
    IMEISV number of the connected electronic device
    """

    alternative_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AlternativeDeviceId"),
        pydantic.Field(
            alias="AlternativeDeviceId", description="Alternative identifier for the connected electronic device"
        ),
    ] = None
    """
    Alternative identifier for the connected electronic device
    """

    device_operating_system: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DeviceOperatingSystem"),
        pydantic.Field(alias="DeviceOperatingSystem", description="Device operating system"),
    ] = None
    """
    Device operating system
    """

    device_operating_system_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DeviceOperatingSystemVersion"),
        pydantic.Field(alias="DeviceOperatingSystemVersion", description="Device operating system version"),
    ] = None
    """
    Device operating system version
    """

    device_binding_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DeviceBindingId"),
        pydantic.Field(
            alias="DeviceBindingId",
            description="An identifier that associates a device uniquely with a specific application",
        ),
    ] = None
    """
    An identifier that associates a device uniquely with a specific application
    """

    last_binding_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="LastBindingDateTime"),
        pydantic.Field(
            alias="LastBindingDateTime", description="Date and time when the device was last bound to the application"
        ),
    ] = None
    """
    Date and time when the device was last bound to the application
    """

    binding_duration: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BindingDuration"),
        pydantic.Field(
            alias="BindingDuration",
            description="ISO 8601 duration since device was last bound (e.g., P30D for 30 days)",
        ),
    ] = None
    """
    ISO 8601 duration since device was last bound (e.g., P30D for 30 days)
    """

    binding_status: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformationBindingStatus],
        FieldMetadata(alias="BindingStatus"),
        pydantic.Field(alias="BindingStatus", description="Current status of the device binding"),
    ] = None
    """
    Current status of the device binding
    """

    device_type: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformationDeviceType],
        FieldMetadata(alias="DeviceType"),
        pydantic.Field(alias="DeviceType", description="Type of device used"),
    ] = None
    """
    Type of device used
    """

    device_manufacturer: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformationDeviceManufacturer],
        FieldMetadata(alias="DeviceManufacturer"),
        pydantic.Field(alias="DeviceManufacturer"),
    ] = None
    device_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DeviceLanguage"),
        pydantic.Field(alias="DeviceLanguage", description="Device language"),
    ] = None
    """
    Device language
    """

    device_local_date_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DeviceLocalDateTime"),
        pydantic.Field(alias="DeviceLocalDateTime", description="Device local time"),
    ] = None
    """
    Device local time
    """

    connection_type: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformationConnectionType],
        FieldMetadata(alias="ConnectionType"),
        pydantic.Field(alias="ConnectionType", description="Type of connection to the internet"),
    ] = None
    """
    Type of connection to the internet
    """

    screen_information: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformationScreenInformation],
        FieldMetadata(alias="ScreenInformation"),
        pydantic.Field(alias="ScreenInformation"),
    ] = None
    battery_status: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformationBatteryStatus],
        FieldMetadata(alias="BatteryStatus"),
        pydantic.Field(alias="BatteryStatus"),
    ] = None
    touch_support: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformationTouchSupport],
        FieldMetadata(alias="TouchSupport"),
        pydantic.Field(alias="TouchSupport"),
    ] = None
    motion_sensors: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformationMotionSensors],
        FieldMetadata(alias="MotionSensors"),
        pydantic.Field(alias="MotionSensors"),
    ] = None
    device_environment_context: typing_extensions.Annotated[
        typing.Optional[typing.List[AeDebtorIndicatorsDeviceInformationDeviceEnvironmentContextItem]],
        FieldMetadata(alias="DeviceEnvironmentContext"),
        pydantic.Field(alias="DeviceEnvironmentContext", description="List of device environment context"),
    ] = None
    """
    List of device environment context
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
