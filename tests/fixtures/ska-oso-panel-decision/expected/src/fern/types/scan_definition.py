

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pointing_correction import PointingCorrection


class ScanDefinition(UniversalBaseModel):
    """
    ScanDefinition represents the instrument configuration for a single scan.

    :param scan_definition_id: the unique ID for this scan definition
    :param scan_duration_ms: scan duration
    :target_ref: ID of target to observe
    :mccs_allocation_ref: ID of MCCS Config
    :target_beam_configuration_refs: SKA LOW sub-array beam configurations to apply during this scan.
    :dish_allocation_ref: SKA MID dish configuration ID during this scan.
    :scan_type_ref: SKA MID scan type ID
    :csp_configuration_ref: SKA MID  Central Signal Processor ID
    :pointing_correction: operation to apply to the pointing correction model.
    """

    scan_definition_id: typing.Optional[str] = None
    scan_duration_ms: float
    target_ref: typing.Optional[str] = None
    mccs_allocation_ref: typing.Optional[str] = None
    dish_allocation_ref: typing.Optional[str] = None
    csp_configuration_ref: typing.Optional[str] = None
    scan_intent: typing.Optional[str] = None
    pointing_correction: typing.Optional[PointingCorrection] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
