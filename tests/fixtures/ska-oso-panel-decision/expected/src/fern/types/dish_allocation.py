

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .scan_definition import ScanDefinition


class DishAllocation(UniversalBaseModel):
    """
    Represents the required dish array for an observation described by an SBDefinition

    :param dish_allocation_id: The identifier of this object within the SBDefinition
    :param selected_subarray_definition: The subarray definition, e.g. AA1. This could be inferred from the
        dish_ids but is stored here as well for UI purposes.
    :param dish_ids: The identifier of the dishes in the allocation, e.g. SKA063
    :param scan_sequence: list of ScanDefinitions to be observed by these dishes
    """

    dish_allocation_id: typing.Optional[str] = None
    selected_subarray_definition: typing.Optional[str] = None
    dish_ids: typing.Optional[typing.List[str]] = None
    scan_sequence: typing.Optional[typing.List[ScanDefinition]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
