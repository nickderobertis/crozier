

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fleet_instance_selector_request_fleet import FleetInstanceSelectorRequestFleet


class FleetInstanceSelectorRequest(UniversalBaseModel):
    fleet: FleetInstanceSelectorRequestFleet = pydantic.Field()
    """
    The fleet reference. For fleets owned by the current project, specify the fleet name. For a fleet from another project, specify `<project name>/<fleet name>` or an object with `project` and `name`.
    """

    instance: int = pydantic.Field()
    """
    The fleet instance number
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
