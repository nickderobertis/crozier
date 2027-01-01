

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Imdbaka(UniversalBaseModel):
    attributes: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Attributes"), pydantic.Field(alias="Attributes")
    ]
    country: typing_extensions.Annotated[str, FieldMetadata(alias="Country"), pydantic.Field(alias="Country")]
    language: typing_extensions.Annotated[str, FieldMetadata(alias="Language"), pydantic.Field(alias="Language")]
    title: typing_extensions.Annotated[str, FieldMetadata(alias="Title"), pydantic.Field(alias="Title")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
