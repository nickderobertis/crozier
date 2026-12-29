

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .value import Value


class FacetBucket(UniversalBaseModel):
    """
    A bucket in a facet is the basic unit of operation. A bucket can comprise either a single value OR a contiguous range of values, depending on the type of the field bucketed. FacetBucket is currently used only for returning the response object.
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of results that match the bucket value. Counts are only returned for searches when count accuracy is ensured. Cloud Search does not guarantee facet counts for any query and facet counts might be present only intermittently, even for identical queries. Do not build dependencies on facet count existence; instead use facet ount percentages which are always returned.
    """

    filter: typing.Optional["Filter"] = pydantic.Field(default=None)
    """
    Filter to be passed in the search request if the corresponding bucket is selected.
    """

    percentage: typing.Optional[int] = pydantic.Field(default=None)
    """
    Percent of results that match the bucket value. The returned value is between (0-100], and is rounded down to an integer if fractional. If the value is not explicitly returned, it represents a percentage value that rounds to 0. Percentages are returned for all searches, but are an estimate. Because percentages are always returned, you should render percentages instead of counts.
    """

    value: typing.Optional[Value] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .composite_filter import CompositeFilter
from .filter import Filter

update_forward_refs(FacetBucket, CompositeFilter=CompositeFilter, Filter=Filter)
