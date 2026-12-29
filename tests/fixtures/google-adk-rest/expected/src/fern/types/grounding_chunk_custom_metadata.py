

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .grounding_chunk_string_list import GroundingChunkStringList


class GroundingChunkCustomMetadata(UniversalBaseModel):
    """
    User provided metadata about the GroundingFact.

    This data type is not supported in Vertex AI.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The key of the metadata.
    """

    numeric_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numericValue"),
        pydantic.Field(
            alias="numericValue",
            description="Optional. The numeric value of the metadata. The expected range for this value depends on the specific `key` used.",
        ),
    ] = None
    """
    Optional. The numeric value of the metadata. The expected range for this value depends on the specific `key` used.
    """

    string_list_value: typing_extensions.Annotated[
        typing.Optional[GroundingChunkStringList],
        FieldMetadata(alias="stringListValue"),
        pydantic.Field(alias="stringListValue", description="Optional. A list of string values for the metadata."),
    ] = None
    """
    Optional. A list of string values for the metadata.
    """

    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(alias="stringValue", description="Optional. The string value of the metadata."),
    ] = None
    """
    Optional. The string value of the metadata.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
