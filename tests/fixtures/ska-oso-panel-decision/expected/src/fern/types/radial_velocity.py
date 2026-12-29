

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .radial_velocity_definition import RadialVelocityDefinition
from .radial_velocity_quantity import RadialVelocityQuantity
from .radial_velocity_reference_frame import RadialVelocityReferenceFrame


class RadialVelocity(UniversalBaseModel):
    """
    Radial velocity measures the line-of-sight velocity of an astronomical
    source.

    In principle, the radial velocity can be converted to and from the target
    redshift. However, these values are persisted separately to give the user
    the option of inputting either value.

    A velocity must also define the reference frame and definition that are
    applicable to the velocity. By default, these have values of:

    - definition = RADIO
    - reference_frame = LSRK
    - redshift = 0.0
    """

    quantity: typing.Optional[RadialVelocityQuantity] = None
    definition: typing.Optional[RadialVelocityDefinition] = None
    reference_frame: typing.Optional[RadialVelocityReferenceFrame] = None
    redshift: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
