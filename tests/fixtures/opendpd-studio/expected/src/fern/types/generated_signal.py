

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .generated_signal_coverage import GeneratedSignalCoverage
from .generated_signal_kind import GeneratedSignalKind
from .generator_analysis import GeneratorAnalysis
from .generator_config import GeneratorConfig


class GeneratedSignal(UniversalBaseModel):
    analysis: GeneratorAnalysis
    config: GeneratorConfig
    coverage: GeneratedSignalCoverage
    download_url: str
    iq_sha256: str
    kind: typing.Optional[GeneratedSignalKind] = None
    signal_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
