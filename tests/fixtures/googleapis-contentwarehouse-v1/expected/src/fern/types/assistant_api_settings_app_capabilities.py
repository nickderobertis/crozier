

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_car_settings_capabilities import AssistantApiCarSettingsCapabilities


class AssistantApiSettingsAppCapabilities(UniversalBaseModel):
    """
    These capabilities are associated with Assistant Settings on devices.
    """

    car_settings_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiCarSettingsCapabilities],
        FieldMetadata(alias="carSettingsCapabilities"),
        pydantic.Field(
            alias="carSettingsCapabilities",
            description="Capabilities that are associated with Assistant Settings on auto surfaces.",
        ),
    ] = None
    """
    Capabilities that are associated with Assistant Settings on auto surfaces.
    """

    reissue_query_after_music_setup: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="reissueQueryAfterMusicSetup"),
        pydantic.Field(
            alias="reissueQueryAfterMusicSetup",
            description="Whether the client supports reissuing query after setting up in Music Settings.",
        ),
    ] = None
    """
    Whether the client supports reissuing query after setting up in Music Settings.
    """

    supports_payments_settings_update: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsPaymentsSettingsUpdate"),
        pydantic.Field(
            alias="supportsPaymentsSettingsUpdate", description="Whether the client supports updating payments setting."
        ),
    ] = None
    """
    Whether the client supports updating payments setting.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
