

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .composite_filter_logic_operator import CompositeFilterLogicOperator


class CompositeFilter(UniversalBaseModel):
    logic_operator: typing_extensions.Annotated[
        typing.Optional[CompositeFilterLogicOperator],
        FieldMetadata(alias="logicOperator"),
        pydantic.Field(alias="logicOperator", description="The logic operator of the sub filter."),
    ] = None
    """
    The logic operator of the sub filter.
    """

    sub_filters: typing_extensions.Annotated[
        typing.Optional[typing.List["Filter"]],
        FieldMetadata(alias="subFilters"),
        pydantic.Field(alias="subFilters", description="Sub filters."),
    ] = None
    """
    Sub filters.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .filter import Filter

update_forward_refs(CompositeFilter, Filter=Filter)
