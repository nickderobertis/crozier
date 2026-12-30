

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_hospitality_card_settings_card_config_module_id import (
    AssistantApiSettingsHospitalityCardSettingsCardConfigModuleId,
)
from .assistant_api_timestamp import AssistantApiTimestamp


class AssistantApiSettingsHospitalityCardSettingsCardConfig(UniversalBaseModel):
    """
    Configuration for hospitality card.
    """

    active_action_required: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="activeActionRequired"),
        pydantic.Field(
            alias="activeActionRequired",
            description="Whether the UI module requires user action. If true, the UI module can peek on to the top of Ambient. See SmartDisplayModuleState::ACTIVE_ACTION_REQUIRED.",
        ),
    ] = None
    """
    Whether the UI module requires user action. If true, the UI module can peek on to the top of Ambient. See SmartDisplayModuleState::ACTIVE_ACTION_REQUIRED.
    """

    dismissable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the UI module is dismissable.
    """

    effective_time: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="effectiveTime"),
        pydantic.Field(
            alias="effectiveTime",
            description="The time that the module is effective and visible to the user. If not set, the module is effective immediately.",
        ),
    ] = None
    """
    The time that the module is effective and visible to the user. If not set, the module is effective immediately.
    """

    expiry_time: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="expiryTime"),
        pydantic.Field(
            alias="expiryTime",
            description="The time that the module is expired and invisible to the user. If not set, the module never expires.",
        ),
    ] = None
    """
    The time that the module is expired and invisible to the user. If not set, the module never expires.
    """

    image_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageUrl"),
        pydantic.Field(alias="imageUrl", description="The image URL for the UI module."),
    ] = None
    """
    The image URL for the UI module.
    """

    module_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsHospitalityCardSettingsCardConfigModuleId],
        FieldMetadata(alias="moduleId"),
        pydantic.Field(alias="moduleId", description="Module ID."),
    ] = None
    """
    Module ID.
    """

    payload_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="payloadQuery"),
        pydantic.Field(
            alias="payloadQuery",
            description="Payload query to the partner AoG action when user responds to UI Module, e.g. “Tell the hotel how my stay is going”.",
        ),
    ] = None
    """
    Payload query to the partner AoG action when user responds to UI Module, e.g. “Tell the hotel how my stay is going”.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the message to be shown to user at the top of the UI Module.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
