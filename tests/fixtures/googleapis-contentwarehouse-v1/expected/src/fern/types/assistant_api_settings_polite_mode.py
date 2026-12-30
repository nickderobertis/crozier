

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsPoliteMode(UniversalBaseModel):
    """
    Polite mode config for the current device. go/polite-mode-dd
    """

    polite_mode_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="politeModeEnabled"), pydantic.Field(alias="politeModeEnabled")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
