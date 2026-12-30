

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .integer_faceting_options import IntegerFacetingOptions
from .integer_operator_options import IntegerOperatorOptions
from .integer_property_options_ordered_ranking import IntegerPropertyOptionsOrderedRanking


class IntegerPropertyOptions(UniversalBaseModel):
    """
    The options for integer properties.
    """

    integer_faceting_options: typing_extensions.Annotated[
        typing.Optional[IntegerFacetingOptions],
        FieldMetadata(alias="integerFacetingOptions"),
        pydantic.Field(
            alias="integerFacetingOptions",
            description="If set, describes integer faceting options for the given integer property. The corresponding integer property should be marked isFacetable.",
        ),
    ] = None
    """
    If set, describes integer faceting options for the given integer property. The corresponding integer property should be marked isFacetable.
    """

    maximum_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="maximumValue"),
        pydantic.Field(
            alias="maximumValue",
            description="The maximum value of the property. The minimum and maximum values for the property are used to rank results according to the ordered ranking. Indexing requests with values greater than the maximum are accepted and ranked with the same weight as items indexed with the maximum value.",
        ),
    ] = None
    """
    The maximum value of the property. The minimum and maximum values for the property are used to rank results according to the ordered ranking. Indexing requests with values greater than the maximum are accepted and ranked with the same weight as items indexed with the maximum value.
    """

    minimum_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="minimumValue"),
        pydantic.Field(
            alias="minimumValue",
            description="The minimum value of the property. The minimum and maximum values for the property are used to rank results according to the ordered ranking. Indexing requests with values less than the minimum are accepted and ranked with the same weight as items indexed with the minimum value.",
        ),
    ] = None
    """
    The minimum value of the property. The minimum and maximum values for the property are used to rank results according to the ordered ranking. Indexing requests with values less than the minimum are accepted and ranked with the same weight as items indexed with the minimum value.
    """

    operator_options: typing_extensions.Annotated[
        typing.Optional[IntegerOperatorOptions],
        FieldMetadata(alias="operatorOptions"),
        pydantic.Field(
            alias="operatorOptions",
            description="If set, describes how the integer should be used as a search operator.",
        ),
    ] = None
    """
    If set, describes how the integer should be used as a search operator.
    """

    ordered_ranking: typing_extensions.Annotated[
        typing.Optional[IntegerPropertyOptionsOrderedRanking],
        FieldMetadata(alias="orderedRanking"),
        pydantic.Field(
            alias="orderedRanking",
            description="Used to specify the ordered ranking for the integer. Can only be used if isRepeatable is false.",
        ),
    ] = None
    """
    Used to specify the ordered ranking for the integer. Can only be used if isRepeatable is false.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
