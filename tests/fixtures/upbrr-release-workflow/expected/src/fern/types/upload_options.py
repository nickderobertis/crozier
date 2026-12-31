

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .interaction_mode import InteractionMode


class UploadOptions(UniversalBaseModel):
    capture_dvd_menus: typing_extensions.Annotated[
        bool, FieldMetadata(alias="CaptureDVDMenus"), pydantic.Field(alias="CaptureDVDMenus")
    ]
    interaction_mode: typing_extensions.Annotated[
        InteractionMode, FieldMetadata(alias="InteractionMode"), pydantic.Field(alias="InteractionMode")
    ]
    keep_folder: typing_extensions.Annotated[
        bool, FieldMetadata(alias="KeepFolder"), pydantic.Field(alias="KeepFolder")
    ]
    keep_images: typing_extensions.Annotated[
        bool, FieldMetadata(alias="KeepImages"), pydantic.Field(alias="KeepImages")
    ]
    no_seed: typing_extensions.Annotated[bool, FieldMetadata(alias="NoSeed"), pydantic.Field(alias="NoSeed")]
    only_id: typing_extensions.Annotated[bool, FieldMetadata(alias="OnlyID"), pydantic.Field(alias="OnlyID")]
    run_log_level: typing_extensions.Annotated[
        str, FieldMetadata(alias="RunLogLevel"), pydantic.Field(alias="RunLogLevel")
    ]
    screens: typing_extensions.Annotated[int, FieldMetadata(alias="Screens"), pydantic.Field(alias="Screens")]
    skip_auto_torrent: typing_extensions.Annotated[
        bool, FieldMetadata(alias="SkipAutoTorrent"), pydantic.Field(alias="SkipAutoTorrent")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
