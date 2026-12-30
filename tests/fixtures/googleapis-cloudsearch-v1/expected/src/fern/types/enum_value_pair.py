

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EnumValuePair(UniversalBaseModel):
    """
    The enumeration value pair defines two things: a required string value and an optional integer value. The string value defines the necessary query term required to retrieve that item, such as *p0* for a priority item. The integer value determines the ranking of that string value relative to other enumerated values for the same property. For example, you might associate *p0* with *0* and define another enum pair such as *p1* and *1*. You must use the integer value in combination with ordered ranking to set the ranking of a given value relative to other enumerated values for the same property name. Here, a ranking order of DESCENDING for *priority* properties results in a ranking boost for items indexed with a value of *p0* compared to items indexed with a value of *p1*. Without a specified ranking order, the integer value has no effect on item ranking.
    """

    integer_value: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="integerValue"),
        pydantic.Field(
            alias="integerValue",
            description="The integer value of the EnumValuePair which must be non-negative. Optional.",
        ),
    ] = None
    """
    The integer value of the EnumValuePair which must be non-negative. Optional.
    """

    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(
            alias="stringValue",
            description="The string value of the EnumValuePair. The maximum length is 32 characters.",
        ),
    ] = None
    """
    The string value of the EnumValuePair. The maximum length is 32 characters.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
