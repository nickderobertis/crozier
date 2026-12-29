

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pa_analysis import PaAnalysis
from .virtual_pa_model import VirtualPaModel
from .virtual_pa_request import VirtualPaRequest
from .virtual_pa_simulation_kind import VirtualPaSimulationKind


class VirtualPaSimulation(UniversalBaseModel):
    analysis: PaAnalysis
    config: VirtualPaRequest
    input_iq_sha256: str
    kernel_sha256: typing.Optional[str] = None
    kind: typing.Optional[VirtualPaSimulationKind] = None
    metadata_url: str
    model: VirtualPaModel
    output_csv_url: str
    output_iq_sha256: str
    paired_csv_url: str
    sample_rate_hz: float
    simulation_id: str
    simulator_source_sha256: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
