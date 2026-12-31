

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .table_structure import TableStructure


class PreviewConvertTableRequest(UniversalBaseModel):
    file: bytes
    table_structure: typing_extensions.Annotated[
        TableStructure, FieldMetadata(alias="tableStructure"), pydantic.Field(alias="tableStructure")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
