

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analyzer_source import AnalyzerSource


class AnalyzerSourceInfo(UniversalBaseModel):
    bandwidth_hz: typing.Optional[float] = None
    columns: typing.Optional[typing.List[str]] = None
    complex_columns: typing.Optional[typing.List[int]] = None
    label: str
    origin: str
    sample_count: int
    sample_rate_hz: typing.Optional[float] = None
    source: AnalyzerSource

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
