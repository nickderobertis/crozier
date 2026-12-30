

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .maintenance_action import MaintenanceAction


class MaintenanceStatusResponseDto(UniversalBaseModel):
    action: MaintenanceAction
    active: bool
    error: typing.Optional[str] = None
    progress: typing.Optional[int] = None
    task: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
