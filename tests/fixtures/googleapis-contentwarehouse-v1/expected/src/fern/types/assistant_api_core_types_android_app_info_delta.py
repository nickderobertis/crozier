

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_android_app_info import AssistantApiCoreTypesAndroidAppInfo
from .assistant_api_core_types_android_app_info_delta_update_type import (
    AssistantApiCoreTypesAndroidAppInfoDeltaUpdateType,
)


class AssistantApiCoreTypesAndroidAppInfoDelta(UniversalBaseModel):
    """
    The change of AndroidAppInfo, e.g. app installation or deletion for incremental delta app info upload.
    """

    android_app_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesAndroidAppInfo],
        FieldMetadata(alias="androidAppInfo"),
        pydantic.Field(
            alias="androidAppInfo", description="The android app information of the provider. Like, Spotify."
        ),
    ] = None
    """
    The android app information of the provider. Like, Spotify.
    """

    last_update_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastUpdateTimestamp"),
        pydantic.Field(
            alias="lastUpdateTimestamp",
            description="The client-side timestamp in millis when the app is last updated, installed or deleted.",
        ),
    ] = None
    """
    The client-side timestamp in millis when the app is last updated, installed or deleted.
    """

    update_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesAndroidAppInfoDeltaUpdateType],
        FieldMetadata(alias="updateType"),
        pydantic.Field(alias="updateType", description="App is installed or deleted."),
    ] = None
    """
    App is installed or deleted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
