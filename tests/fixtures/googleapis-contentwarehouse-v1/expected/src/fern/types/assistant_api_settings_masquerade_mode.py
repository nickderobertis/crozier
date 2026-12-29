

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_timestamp import AssistantApiTimestamp


class AssistantApiSettingsMasqueradeMode(UniversalBaseModel):
    """
    Guest mode for the current device. go/assistant-guest-mode-summary
    """

    last_enter_guest_mode_timestamp: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="lastEnterGuestModeTimestamp"),
        pydantic.Field(alias="lastEnterGuestModeTimestamp"),
    ] = None
    last_exit_guest_mode_timestamp: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="lastExitGuestModeTimestamp"),
        pydantic.Field(alias="lastExitGuestModeTimestamp"),
    ] = None
    masquerade_mode_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="masqueradeModeEnabled"),
        pydantic.Field(alias="masqueradeModeEnabled"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
