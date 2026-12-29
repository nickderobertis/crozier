

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .csp_configuration import CspConfiguration
from .dish_allocation import DishAllocation
from .mccs_allocation import MccsAllocation
from .metadata import Metadata
from .sb_definition_activities_value import SbDefinitionActivitiesValue
from .scan_definition import ScanDefinition
from .sdp_configuration import SdpConfiguration
from .target import Target
from .telescope_type import TelescopeType


class SbDefinition(UniversalBaseModel):
    """
    SKA scheduling block
    """

    interface: typing.Optional[str] = None
    sbd_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    telescope: typing.Optional[TelescopeType] = None
    metadata: typing.Optional[Metadata] = None
    prj_ref: typing.Optional[str] = None
    activities: typing.Optional[typing.Dict[str, typing.Optional[SbDefinitionActivitiesValue]]] = None
    targets: typing.Optional[typing.List[Target]] = None
    csp_configurations: typing.Optional[typing.List[CspConfiguration]] = None
    dish_allocations: typing.Optional[DishAllocation] = None
    mccs_allocation: typing.Optional[MccsAllocation] = None
    sdp_configurations: typing.Optional[typing.List[SdpConfiguration]] = None
    scan_definitions: typing.Optional[typing.List[ScanDefinition]] = None
    scan_sequence: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
