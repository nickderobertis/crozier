

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .pump_module_info import PumpModuleInfo
from .sub_component_info import SubComponentInfo


class PumpInfo(SubComponentInfo):
    """
    Pump information. Only present if a pump is attached.
    """

    module1: PumpModuleInfo
    module2: typing.Optional[PumpModuleInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
