

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_entity_profile_attribute_value_type import NlpSaftEntityProfileAttributeValueType


class NlpSaftEntityProfileAttribute(UniversalBaseModel):
    bool_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="boolValue"),
        pydantic.Field(alias="boolValue", description="Boolean attribute value, e.g. for IsDeceased."),
    ] = None
    """
    Boolean attribute value, e.g. for IsDeceased.
    """

    float_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="floatValue"),
        pydantic.Field(alias="floatValue", description="Double attribute value, e.g. for height/weight."),
    ] = None
    """
    Double attribute value, e.g. for height/weight.
    """

    int_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="intValue"),
        pydantic.Field(alias="intValue", description='Integer attribute value, e.g. IntId("April").'),
    ] = None
    """
    Integer attribute value, e.g. IntId("April").
    """

    language: typing.Optional[int] = pydantic.Field(default=None)
    """
    Language, in case the attribute value is a string.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    String name of the type of attribute, e.g. /birth/date
    """

    type_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="typeId"),
        pydantic.Field(alias="typeId", description="Any id of the type of the attribute, e.g. IntId(/birth/date)"),
    ] = None
    """
    Any id of the type of the attribute, e.g. IntId(/birth/date)
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    String attribute value, e.g. "April 2010" or "3,235,121".
    """

    value_type: typing_extensions.Annotated[
        typing.Optional[NlpSaftEntityProfileAttributeValueType],
        FieldMetadata(alias="valueType"),
        pydantic.Field(alias="valueType", description="The type of the value."),
    ] = None
    """
    The type of the value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
