

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .converter_type import ConverterType


class StructureSummary(UniversalBaseModel):
    """
    This is a summary of a structure.
    It only contains the converterType to identify the use of the structure.
    """

    converter_type: typing_extensions.Annotated[
        ConverterType, FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
