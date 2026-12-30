

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .query_operator_type import QueryOperatorType


class QueryOperator(UniversalBaseModel):
    """
    The definition of a operator that can be used in a Search/Suggest request.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Display name of the operator"),
    ] = None
    """
    Display name of the operator
    """

    enum_values: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="enumValues"),
        pydantic.Field(
            alias="enumValues",
            description="Potential list of values for the opeatror field. This field is only filled when we can safely enumerate all the possible values of this operator.",
        ),
    ] = None
    """
    Potential list of values for the opeatror field. This field is only filled when we can safely enumerate all the possible values of this operator.
    """

    greater_than_operator_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="greaterThanOperatorName"),
        pydantic.Field(
            alias="greaterThanOperatorName",
            description="Indicates the operator name that can be used to isolate the property using the greater-than operator.",
        ),
    ] = None
    """
    Indicates the operator name that can be used to isolate the property using the greater-than operator.
    """

    is_facetable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFacetable"),
        pydantic.Field(alias="isFacetable", description="Can this operator be used to get facets."),
    ] = None
    """
    Can this operator be used to get facets.
    """

    is_repeatable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRepeatable"),
        pydantic.Field(alias="isRepeatable", description="Indicates if multiple values can be set for this property."),
    ] = None
    """
    Indicates if multiple values can be set for this property.
    """

    is_returnable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isReturnable"),
        pydantic.Field(
            alias="isReturnable",
            description="Will the property associated with this facet be returned as part of search results.",
        ),
    ] = None
    """
    Will the property associated with this facet be returned as part of search results.
    """

    is_sortable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSortable"),
        pydantic.Field(alias="isSortable", description="Can this operator be used to sort results."),
    ] = None
    """
    Can this operator be used to sort results.
    """

    is_suggestable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSuggestable"),
        pydantic.Field(alias="isSuggestable", description="Can get suggestions for this field."),
    ] = None
    """
    Can get suggestions for this field.
    """

    less_than_operator_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lessThanOperatorName"),
        pydantic.Field(
            alias="lessThanOperatorName",
            description="Indicates the operator name that can be used to isolate the property using the less-than operator.",
        ),
    ] = None
    """
    Indicates the operator name that can be used to isolate the property using the less-than operator.
    """

    object_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectType"),
        pydantic.Field(
            alias="objectType",
            description="The name of the object corresponding to the operator. This field is only filled for schema-specific operators, and is unset for common operators.",
        ),
    ] = None
    """
    The name of the object corresponding to the operator. This field is only filled for schema-specific operators, and is unset for common operators.
    """

    operator_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="operatorName"),
        pydantic.Field(alias="operatorName", description="The name of the operator."),
    ] = None
    """
    The name of the operator.
    """

    type: typing.Optional[QueryOperatorType] = pydantic.Field(default=None)
    """
    The type of the operator.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
