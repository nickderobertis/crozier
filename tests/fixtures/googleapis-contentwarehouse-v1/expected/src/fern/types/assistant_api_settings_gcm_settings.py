

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsGcmSettings(UniversalBaseModel):
    gcm_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gcmId"), pydantic.Field(alias="gcmId")
    ] = None
    gcm_package: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gcmPackage"), pydantic.Field(alias="gcmPackage")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
