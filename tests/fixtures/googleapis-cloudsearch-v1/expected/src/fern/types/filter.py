

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .value_filter import ValueFilter


class Filter(UniversalBaseModel):
    """
    A generic way of expressing filters in a query, which supports two approaches: **1. Setting a ValueFilter.** The name must match an operator_name defined in the schema for your data source. **2. Setting a CompositeFilter.** The filters are evaluated using the logical operator. The top-level operators can only be either an AND or a NOT. AND can appear only at the top-most level. OR can appear only under a top-level AND.
    """

    composite_filter: typing_extensions.Annotated[
        typing.Optional["CompositeFilter"],
        FieldMetadata(alias="compositeFilter"),
        pydantic.Field(alias="compositeFilter"),
    ] = None
    value_filter: typing_extensions.Annotated[
        typing.Optional[ValueFilter], FieldMetadata(alias="valueFilter"), pydantic.Field(alias="valueFilter")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .composite_filter import CompositeFilter

update_forward_refs(Filter, CompositeFilter=CompositeFilter)
