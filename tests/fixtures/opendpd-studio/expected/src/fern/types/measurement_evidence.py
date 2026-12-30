

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capture_alignment import CaptureAlignment
from .measurement_conditions import MeasurementConditions


class MeasurementEvidence(UniversalBaseModel):
    """
    Stored as ``measurement.json`` in the run and embedded in every result of the run.
    """

    apply_run_id: str
    attestation: str
    captures: typing.List[CaptureAlignment]
    conditions: MeasurementConditions
    declared_power_difference_db: typing.Optional[float] = None
    level_difference_db: typing.Optional[float] = None
    played_sha256: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
