

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vec3 import Vec3


class EnvironmentSnapshot(UniversalBaseModel):
    pressure_pa: float
    density_kg_m3: float
    dynamic_pressure_pa: float
    ocean_density_kg_m3: float
    terrain_radius_m: float
    accel_body: Vec3
    angular_accel_body: Vec3
    g_force: float = pydantic.Field()
    """
    |accel| / g0.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
