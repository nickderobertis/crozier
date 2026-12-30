

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_teleport_teleport_nickname_signals import AssistantTeleportTeleportNicknameSignals
from .quality_actions_app_info_source_data_allow_list_source_data import (
    QualityActionsAppInfoSourceDataAllowListSourceData,
)
from .quality_actions_app_info_source_data_media_provider_source_data import (
    QualityActionsAppInfoSourceDataMediaProviderSourceData,
)
from .quality_actions_app_info_source_data_source import QualityActionsAppInfoSourceDataSource


class QualityActionsAppInfoSourceData(UniversalBaseModel):
    """
    This deprecates the above: * confidence=3 * source=4 This allows us to merge AppInfo data per package_name.
    """

    allow_list_source_data: typing_extensions.Annotated[
        typing.Optional[QualityActionsAppInfoSourceDataAllowListSourceData],
        FieldMetadata(alias="allowListSourceData"),
        pydantic.Field(alias="allowListSourceData"),
    ] = None
    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence from navboost.
    """

    install: typing.Optional[str] = pydantic.Field(default=None)
    """
    Number of installs from marmot.
    """

    is_categorical: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isCategorical"), pydantic.Field(alias="isCategorical")
    ] = None
    media_provider_source_data: typing_extensions.Annotated[
        typing.Optional[QualityActionsAppInfoSourceDataMediaProviderSourceData],
        FieldMetadata(alias="mediaProviderSourceData"),
        pydantic.Field(alias="mediaProviderSourceData"),
    ] = None
    source: typing.Optional[QualityActionsAppInfoSourceDataSource] = None
    teleport_source_data: typing_extensions.Annotated[
        typing.Optional[AssistantTeleportTeleportNicknameSignals],
        FieldMetadata(alias="teleportSourceData"),
        pydantic.Field(alias="teleportSourceData", description="Signals present when the source is TELEPORT."),
    ] = None
    """
    Signals present when the source is TELEPORT.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
