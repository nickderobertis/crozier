

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dataset_origin import DatasetOrigin
from .signal_spec import SignalSpec


class BuiltinDatasetInfo(UniversalBaseModel):
    dataset_format: str
    description: str
    has_demodulator: bool
    n_samples: typing.Optional[int] = None
    name: str
    origin: DatasetOrigin
    problem: typing.Optional[str] = None
    raw_sha256: str
    signal: SignalSpec

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
