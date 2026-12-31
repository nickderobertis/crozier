

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseNameVariant(UniversalBaseModel):
    clean_name: typing_extensions.Annotated[str, FieldMetadata(alias="CleanName"), pydantic.Field(alias="CleanName")]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    name_no_tag: typing_extensions.Annotated[str, FieldMetadata(alias="NameNoTag"), pydantic.Field(alias="NameNoTag")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
