

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .installation_settings_data_item_additional_compensation_types_item import (
    InstallationSettingsDataItemAdditionalCompensationTypesItem,
)
from .installation_settings_data_item_leave_types_item import InstallationSettingsDataItemLeaveTypesItem


class InstallationSettingsDataItem(UniversalBaseModel):
    leave_types: typing.Optional[typing.List[InstallationSettingsDataItemLeaveTypesItem]] = None
    additional_compensation_types: typing.Optional[
        typing.List[InstallationSettingsDataItemAdditionalCompensationTypesItem]
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
