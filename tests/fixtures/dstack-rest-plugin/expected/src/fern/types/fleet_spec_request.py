

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fleet_configuration_request import FleetConfigurationRequest
from .profile_request import ProfileRequest


class FleetSpecRequest(UniversalBaseModel):
    configuration: FleetConfigurationRequest
    configuration_path: typing.Optional[str] = None
    profile: ProfileRequest
    autocreated: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
