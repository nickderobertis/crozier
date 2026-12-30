

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_device_feature_filters_targets_item import (
    AssistantApiSettingsDeviceFeatureFiltersTargetsItem,
)
from .assistant_api_settings_feature_filters import AssistantApiSettingsFeatureFilters


class AssistantApiSettingsDeviceFeatureFilters(UniversalBaseModel):
    """
    Defines a set of restrictions on particular device features for a certain set of users. Design: go/home-ft-settings-storage PRD: go/home-family-tools-prd
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enables/disables all the filters at the same time. For new devices or non-Cast devices this is always false.
    """

    feature_filters: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsFeatureFilters],
        FieldMetadata(alias="featureFilters"),
        pydantic.Field(
            alias="featureFilters", description="The filters (feature restrictions) to apply when `enabled` is true."
        ),
    ] = None
    """
    The filters (feature restrictions) to apply when `enabled` is true.
    """

    targets: typing.Optional[typing.List[AssistantApiSettingsDeviceFeatureFiltersTargetsItem]] = pydantic.Field(
        default=None
    )
    """
    The set of users of this device that will have these settings applied. Must have at least one element.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
