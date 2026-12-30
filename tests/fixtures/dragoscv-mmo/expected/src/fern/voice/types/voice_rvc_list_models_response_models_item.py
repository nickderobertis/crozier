

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class VoiceRvcListModelsResponseModelsItem(UniversalBaseModel):
    id: str
    path: str
    pth: str
    index: typing.Optional[str] = None
    size_mb: typing_extensions.Annotated[float, FieldMetadata(alias="sizeMB"), pydantic.Field(alias="sizeMB")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
