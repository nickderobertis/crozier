

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .facet_bucket import FacetBucket


class FacetResult(UniversalBaseModel):
    """
    Source specific facet response
    """

    buckets: typing.Optional[typing.List[FacetBucket]] = pydantic.Field(default=None)
    """
    FacetBuckets for values in response containing at least a single result with the corresponding filter.
    """

    object_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectType"),
        pydantic.Field(
            alias="objectType", description="Object type for which facet results are returned. Can be empty."
        ),
    ] = None
    """
    Object type for which facet results are returned. Can be empty.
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
            alias="sourceName", description="Source name for which facet results are returned. Will not be empty."
        ),
    ] = None
    """
    Source name for which facet results are returned. Will not be empty.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(FacetResult)
