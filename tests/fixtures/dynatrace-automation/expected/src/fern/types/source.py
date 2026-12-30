

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .source_model import SourceModel


class Source(UniversalBaseModel):
    model: SourceModel
    id: str
    str: str
    user_str: typing_extensions.Annotated[str, FieldMetadata(alias="userStr"), pydantic.Field(alias="userStr")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
