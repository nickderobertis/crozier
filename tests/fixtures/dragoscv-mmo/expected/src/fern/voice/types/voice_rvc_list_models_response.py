

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .voice_rvc_list_models_response_models_item import VoiceRvcListModelsResponseModelsItem


class VoiceRvcListModelsResponse(UniversalBaseModel):
    models: typing.List[VoiceRvcListModelsResponseModelsItem]
    models_root: typing_extensions.Annotated[str, FieldMetadata(alias="modelsRoot"), pydantic.Field(alias="modelsRoot")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
