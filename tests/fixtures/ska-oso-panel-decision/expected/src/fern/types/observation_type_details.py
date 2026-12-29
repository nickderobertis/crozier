

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quantity import Quantity
from .supplied import Supplied


class ObservationTypeDetails(UniversalBaseModel):
    observation_type: str = pydantic.Field()
    """
    Observation type
    """

    bandwidth: Quantity = pydantic.Field()
    """
    Bandwidth
    """

    central_frequency: Quantity = pydantic.Field()
    """
    Central Frequency
    """

    supplied: typing.Optional[Supplied] = pydantic.Field(default=None)
    """
    Integration Time or sensitivity object
    """

    spectral_resolution: typing.Optional[str] = pydantic.Field(default=None)
    """
    Spectral Resolution
    """

    effective_resolution: typing.Optional[str] = pydantic.Field(default=None)
    """
    Effective resolution
    """

    image_weighting: typing.Optional[str] = pydantic.Field(default=None)
    """
    Image Weighting
    """

    robust: typing.Optional[str] = pydantic.Field(default=None)
    """
    a Briggs image weighting parameter to balance sensitivity and resolution
    """

    spectral_averaging: typing.Optional[str] = pydantic.Field(default=None)
    """
    Spectral Averaging
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
