

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sub_array_low import SubArrayLow
from .subarray_beam_configuration import SubarrayBeamConfiguration


class MccsAllocation(UniversalBaseModel):
    """
    MCCSAllocation is a Python representation of the MCCS allocation segment
    of a scheduling block.

    :param mccs_allocation_id: stations ID's to allocate
    :param selected_subarray_definition: name of pre-defined/standard configuration
    :param subarray_beams: subarray beam list
    """

    mccs_allocation_id: str
    selected_subarray_definition: SubArrayLow
    subarray_beams: typing.List[SubarrayBeamConfiguration]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
