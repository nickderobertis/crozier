

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1histogram_query_property_name_filter import (
    GoogleCloudContentwarehouseV1HistogramQueryPropertyNameFilter,
)


class GoogleCloudContentwarehouseV1HistogramQuery(UniversalBaseModel):
    """
    The histogram request.
    """

    filters: typing.Optional[GoogleCloudContentwarehouseV1HistogramQueryPropertyNameFilter] = pydantic.Field(
        default=None
    )
    """
    Optional. Filter the result of histogram query by the property names. It only works with histogram query count('FilterableProperties'). It is an optional. It will perform histogram on all the property names for all the document schemas. Setting this field will have a better performance.
    """

    histogram_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="histogramQuery"),
        pydantic.Field(
            alias="histogramQuery",
            description="An expression specifies a histogram request against matching documents for searches. See SearchDocumentsRequest.histogram_queries for details about syntax.",
        ),
    ] = None
    """
    An expression specifies a histogram request against matching documents for searches. See SearchDocumentsRequest.histogram_queries for details about syntax.
    """

    require_precise_result_size: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="requirePreciseResultSize"),
        pydantic.Field(
            alias="requirePreciseResultSize",
            description="Controls if the histogram query requires the return of a precise count. Enable this flag may adversely impact performance. Defaults to true.",
        ),
    ] = None
    """
    Controls if the histogram query requires the return of a precise count. Enable this flag may adversely impact performance. Defaults to true.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
