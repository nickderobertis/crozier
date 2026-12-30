

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .integer_faceting_options import IntegerFacetingOptions


class FacetOptions(UniversalBaseModel):
    """
    Specifies operators to return facet results for. There will be one FacetResult for every source_name/object_type/operator_name combination.
    """

    integer_faceting_options: typing_extensions.Annotated[
        typing.Optional[IntegerFacetingOptions],
        FieldMetadata(alias="integerFacetingOptions"),
        pydantic.Field(
            alias="integerFacetingOptions",
            description="If set, describes integer faceting options for the given integer property. The corresponding integer property in the schema should be marked isFacetable. The number of buckets returned would be minimum of this and num_facet_buckets.",
        ),
    ] = None
    """
    If set, describes integer faceting options for the given integer property. The corresponding integer property in the schema should be marked isFacetable. The number of buckets returned would be minimum of this and num_facet_buckets.
    """

    num_facet_buckets: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numFacetBuckets"),
        pydantic.Field(
            alias="numFacetBuckets",
            description="Maximum number of facet buckets that should be returned for this facet. Defaults to 10. Maximum value is 100.",
        ),
    ] = None
    """
    Maximum number of facet buckets that should be returned for this facet. Defaults to 10. Maximum value is 100.
    """

    object_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectType"),
        pydantic.Field(
            alias="objectType",
            description="If object_type is set, only those objects of that type will be used to compute facets. If empty, then all objects will be used to compute facets.",
        ),
    ] = None
    """
    If object_type is set, only those objects of that type will be used to compute facets. If empty, then all objects will be used to compute facets.
    """

    operator_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="operatorName"),
        pydantic.Field(
            alias="operatorName",
            description="The name of the operator chosen for faceting. @see cloudsearch.SchemaPropertyOptions",
        ),
    ] = None
    """
    The name of the operator chosen for faceting. @see cloudsearch.SchemaPropertyOptions
    """

    source_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceName"),
        pydantic.Field(
            alias="sourceName",
            description="Source name to facet on. Format: datasources/{source_id} If empty, all data sources will be used.",
        ),
    ] = None
    """
    Source name to facet on. Format: datasources/{source_id} If empty, all data sources will be used.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
