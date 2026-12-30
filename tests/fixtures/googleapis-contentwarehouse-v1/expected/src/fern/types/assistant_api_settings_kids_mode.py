

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsKidsMode(UniversalBaseModel):
    """
    Kids mode config for the current device. go/aff-parentalsupervision-dd
    """

    kids_mode_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="kidsModeEnabled"), pydantic.Field(alias="kidsModeEnabled")
    ] = None
    obfuscated_gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obfuscatedGaiaId"),
        pydantic.Field(
            alias="obfuscatedGaiaId",
            description="Identifier of the account currently specified to be used with kids mode.",
        ),
    ] = None
    """
    Identifier of the account currently specified to be used with kids mode.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
