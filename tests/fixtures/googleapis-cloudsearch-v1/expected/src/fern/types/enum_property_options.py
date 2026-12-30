

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enum_operator_options import EnumOperatorOptions
from .enum_property_options_ordered_ranking import EnumPropertyOptionsOrderedRanking
from .enum_value_pair import EnumValuePair


class EnumPropertyOptions(UniversalBaseModel):
    """
    The options for enum properties, which allow you to define a restricted set of strings to match user queries, set rankings for those string values, and define an operator name to be paired with those strings so that users can narrow results to only items with a specific value. For example, for items in a request tracking system with priority information, you could define *p0* as an allowable enum value and tie this enum to the operator name *priority* so that search users could add *priority:p0* to their query to restrict the set of results to only those items indexed with the value *p0*.
    """

    operator_options: typing_extensions.Annotated[
        typing.Optional[EnumOperatorOptions],
        FieldMetadata(alias="operatorOptions"),
        pydantic.Field(
            alias="operatorOptions", description="If set, describes how the enum should be used as a search operator."
        ),
    ] = None
    """
    If set, describes how the enum should be used as a search operator.
    """

    ordered_ranking: typing_extensions.Annotated[
        typing.Optional[EnumPropertyOptionsOrderedRanking],
        FieldMetadata(alias="orderedRanking"),
        pydantic.Field(
            alias="orderedRanking",
            description="Used to specify the ordered ranking for the enumeration that determines how the integer values provided in the possible EnumValuePairs are used to rank results. If specified, integer values must be provided for all possible EnumValuePair values given for this property. Can only be used if isRepeatable is false.",
        ),
    ] = None
    """
    Used to specify the ordered ranking for the enumeration that determines how the integer values provided in the possible EnumValuePairs are used to rank results. If specified, integer values must be provided for all possible EnumValuePair values given for this property. Can only be used if isRepeatable is false.
    """

    possible_values: typing_extensions.Annotated[
        typing.Optional[typing.List[EnumValuePair]],
        FieldMetadata(alias="possibleValues"),
        pydantic.Field(
            alias="possibleValues",
            description="The list of possible values for the enumeration property. All EnumValuePairs must provide a string value. If you specify an integer value for one EnumValuePair, then all possible EnumValuePairs must provide an integer value. Both the string value and integer value must be unique over all possible values. Once set, possible values cannot be removed or modified. If you supply an ordered ranking and think you might insert additional enum values in the future, leave gaps in the initial integer values to allow adding a value in between previously registered values. The maximum number of elements is 100.",
        ),
    ] = None
    """
    The list of possible values for the enumeration property. All EnumValuePairs must provide a string value. If you specify an integer value for one EnumValuePair, then all possible EnumValuePairs must provide an integer value. Both the string value and integer value must be unique over all possible values. Once set, possible values cannot be removed or modified. If you supply an ordered ranking and think you might insert additional enum values in the future, leave gaps in the initial integer values to allow adding a value in between previously registered values. The maximum number of elements is 100.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
