

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .power_state import PowerState
from .rot_state import RotState


class SpState(UniversalBaseModel):
    base_mac_address: typing.List[int]
    hubris_archive_id: str
    model: str
    power_state: PowerState
    revision: int
    rot: RotState
    serial_number: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
