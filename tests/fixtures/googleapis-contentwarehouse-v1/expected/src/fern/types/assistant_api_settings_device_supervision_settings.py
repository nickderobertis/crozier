

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_device_downtime_settings import AssistantApiSettingsDeviceDowntimeSettings
from .assistant_api_settings_device_feature_filters import AssistantApiSettingsDeviceFeatureFilters


class AssistantApiSettingsDeviceSupervisionSettings(UniversalBaseModel):
    downtime_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDeviceDowntimeSettings],
        FieldMetadata(alias="downtimeSettings"),
        pydantic.Field(
            alias="downtimeSettings",
            description="Specification of times that a device shouldn't respond to certain users. See go/home-ft-prd.",
        ),
    ] = None
    """
    Specification of times that a device shouldn't respond to certain users. See go/home-ft-prd.
    """

    feature_filters: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDeviceFeatureFilters],
        FieldMetadata(alias="featureFilters"),
        pydantic.Field(
            alias="featureFilters",
            description="Restrictions on features that certain users can access on a device. See go/home-ft-prd.",
        ),
    ] = None
    """
    Restrictions on features that certain users can access on a device. See go/home-ft-prd.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
