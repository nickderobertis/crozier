

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .settings_storage_asset_presets_item_fit import SettingsStorageAssetPresetsItemFit
from .settings_storage_asset_presets_item_format import SettingsStorageAssetPresetsItemFormat
from .settings_storage_asset_presets_item_transforms_item import SettingsStorageAssetPresetsItemTransformsItem


class SettingsStorageAssetPresetsItem(UniversalBaseModel):
    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Key for the asset. Used in the assets endpoint.
    """

    fit: typing.Optional[SettingsStorageAssetPresetsItemFit] = pydantic.Field(default=None)
    """
    Whether to crop the thumbnail to match the size, or maintain the aspect ratio.
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    Width of the thumbnail.
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Height of the thumbnail.
    """

    without_enlargement: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="withoutEnlargement"),
        pydantic.Field(alias="withoutEnlargement", description="No image upscale"),
    ] = None
    """
    No image upscale
    """

    quality: typing.Optional[int] = pydantic.Field(default=None)
    """
    Quality of the compression used.
    """

    format: typing.Optional[SettingsStorageAssetPresetsItemFormat] = pydantic.Field(default=None)
    """
    Reformat output image
    """

    transforms: typing.Optional[typing.List[SettingsStorageAssetPresetsItemTransformsItem]] = pydantic.Field(
        default=None
    )
    """
    Additional transformations to apply
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
