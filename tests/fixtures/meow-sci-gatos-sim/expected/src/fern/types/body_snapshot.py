

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .atmosphere_snapshot import AtmosphereSnapshot
from .ocean_snapshot import OceanSnapshot
from .orbit_snapshot import OrbitSnapshot
from .vec3 import Vec3


class BodySnapshot(UniversalBaseModel):
    id: str
    class_: typing_extensions.Annotated[
        str, FieldMetadata(alias="class"), pydantic.Field(alias="class", description="Planet | Moon | Star | …")
    ]
    """
    Planet | Moon | Star | …
    """

    parent_id: typing.Optional[str] = None
    child_ids: typing.List[str]
    mass: float
    mean_radius: float
    mu: float = pydantic.Field()
    """
    Standard gravitational parameter
    """

    soi_meters: float
    rotation_rate_rad_s: float
    position_ecl: Vec3
    velocity_ecl: Vec3
    orbit: typing.Optional[OrbitSnapshot] = None
    atmosphere: typing.Optional[AtmosphereSnapshot] = None
    ocean: typing.Optional[OceanSnapshot] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
