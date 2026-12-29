

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .vehicle_under_carriage_traction_choice_tracks_case_track_type import (
    VehicleUnderCarriageTractionChoiceTracksCaseTrackType,
)


class VehicleUnderCarriageTractionChoiceTracksCase(UniversalBaseModel):
    """
    In case it has tracks
    """

    number_tracks: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="number-tracks"),
        pydantic.Field(alias="number-tracks", description="number of tracks"),
    ] = None
    """
    number of tracks
    """

    track_type: typing_extensions.Annotated[
        typing.Optional[VehicleUnderCarriageTractionChoiceTracksCaseTrackType],
        FieldMetadata(alias="track-type"),
        pydantic.Field(alias="track-type", description="Track material"),
    ] = None
    """
    Track material
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
