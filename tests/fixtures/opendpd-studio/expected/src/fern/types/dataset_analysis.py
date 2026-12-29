

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dataset_analysis_version import DatasetAnalysisVersion
from .diagnostic_report import DiagnosticReport
from .inspection_am import InspectionAm
from .inspection_constellation import InspectionConstellation
from .inspection_iq import InspectionIq
from .inspection_measurement import InspectionMeasurement
from .inspection_spectrum import InspectionSpectrum
from .inspection_time import InspectionTime


class DatasetAnalysis(UniversalBaseModel):
    am: typing.Optional[InspectionAm] = None
    constellation: typing.Optional[InspectionConstellation] = None
    data_version: str
    dataset_id: str
    diagnostics: DiagnosticReport
    inspection_ready: bool
    iq: typing.Optional[InspectionIq] = None
    measurements: typing.List[InspectionMeasurement]
    metadata_complete: bool
    notes: typing.Optional[typing.List[str]] = None
    sample_range: typing.List[typing.Any]
    spectrum: typing.Optional[InspectionSpectrum] = None
    time: typing.Optional[InspectionTime] = None
    total_samples: int
    version: typing.Optional[DatasetAnalysisVersion] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
