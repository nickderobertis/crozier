

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .observation_sets_array_details import ObservationSetsArrayDetails
from .observation_type_details import ObservationTypeDetails


class ObservationSets(UniversalBaseModel):
    observation_set_id: str = pydantic.Field()
    """
    Unique identifier for Observation Sets
    """

    group_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Grouping identifier
    """

    observing_band: str = pydantic.Field()
    """
    Observing Band
    """

    elevation: typing.Optional[int] = pydantic.Field(default=None)
    """
    Elevation from the horizon to be used
    """

    array_details: ObservationSetsArrayDetails = pydantic.Field()
    """
    Array details specific to the telescope selected
    """

    observation_type_details: ObservationTypeDetails = pydantic.Field()
    """
    Observation type details
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
