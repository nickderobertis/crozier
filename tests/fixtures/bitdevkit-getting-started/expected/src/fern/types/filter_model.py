

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .composite_specification import CompositeSpecification
from .filter_criteria import FilterCriteria
from .filter_order_criteria import FilterOrderCriteria
from .specification_node import SpecificationNode


class FilterModel(UniversalBaseModel):
    page: typing.Optional[int] = None
    page_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pageSize"), pydantic.Field(alias="pageSize")
    ] = None
    no_tracking: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noTracking"), pydantic.Field(alias="noTracking")
    ] = None
    orderings: typing.Optional[typing.List[FilterOrderCriteria]] = None
    filters: typing.Optional[typing.List[typing.Any]] = None
    includes: typing.Optional[typing.List[str]] = None
    hierarchy: typing.Optional[str] = None
    hierarchy_max_depth: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="hierarchyMaxDepth"), pydantic.Field(alias="hierarchyMaxDepth")
    ] = None
    filter_criteria_schema: typing_extensions.Annotated[
        typing.Optional[FilterCriteria],
        FieldMetadata(alias="_FilterCriteriaSchema"),
        pydantic.Field(alias="_FilterCriteriaSchema"),
    ] = None
    composite_specification_schema: typing_extensions.Annotated[
        typing.Optional[CompositeSpecification],
        FieldMetadata(alias="_CompositeSpecificationSchema"),
        pydantic.Field(alias="_CompositeSpecificationSchema"),
    ] = None
    specification_node_schema: typing_extensions.Annotated[
        typing.Optional[SpecificationNode],
        FieldMetadata(alias="_SpecificationNodeSchema"),
        pydantic.Field(alias="_SpecificationNodeSchema"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
