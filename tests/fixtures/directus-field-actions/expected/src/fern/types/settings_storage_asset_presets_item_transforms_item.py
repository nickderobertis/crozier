

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settings_storage_asset_presets_item_transforms_item_arguments_item import (
    SettingsStorageAssetPresetsItemTransformsItemArgumentsItem,
)


class SettingsStorageAssetPresetsItemTransformsItem(UniversalBaseModel):
    method: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Sharp method name
    """

    arguments: typing.Optional[typing.List[SettingsStorageAssetPresetsItemTransformsItemArgumentsItem]] = (
        pydantic.Field(default=None)
    )
    """
    A list of arguments to pass to the Sharp method
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
