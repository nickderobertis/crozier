

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_extent_units import NlpSemanticParsingLocalExtentUnits


class NlpSemanticParsingLocalExtent(UniversalBaseModel):
    non_specific_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="nonSpecificValue"),
        pydantic.Field(alias="nonSpecificValue", description='True for values like "a few".'),
    ] = None
    """
    True for values like "a few".
    """

    units: typing.Optional[NlpSemanticParsingLocalExtentUnits] = None
    units_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="unitsString"),
        pydantic.Field(alias="unitsString", description="String representation, e.g., for debug."),
    ] = None
    """
    String representation, e.g., for debug.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    For approximate values such as "a few" or "several", we populate |value| with a specific numeric value which is a generous (i.e., high) interpretation of the text, and we set |non_specific_value| to true.
    """

    value_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="valueString"),
        pydantic.Field(alias="valueString", description='Can hold numbers as well as "a few".'),
    ] = None
    """
    Can hold numbers as well as "a few".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
