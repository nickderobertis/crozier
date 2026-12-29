

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .aperture import Aperture
from .scan_definition import ScanDefinition


class SubarrayBeamConfiguration(UniversalBaseModel):
    """
    SubarrayBeamConfiguration specifies how SKA LOW sub-array should be
    configured.

    :param apertures: list of aperture in this subarray
    :param subarray_beam_id: ID of subarray beam this config maps to
    :param scan_sequence: a list of ScanDefinitions that this SubarrayBeam
        will perform. Note the number of ScanDefinitions and the duration
        of each them should be the same for each SubarrayBeam in the SBDefinition
    """

    apertures: typing.List[Aperture]
    subarray_beam_id: int
    scan_sequence: typing.Optional[typing.List[ScanDefinition]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
