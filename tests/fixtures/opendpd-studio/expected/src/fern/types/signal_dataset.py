

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analyzer_source_info import AnalyzerSourceInfo
from .signal_dataset_kind import SignalDatasetKind


class SignalDataset(UniversalBaseModel):
    dataset_id: str
    download_url: typing.Optional[str] = None
    kind: SignalDatasetKind
    name: str
    requested_name: str
    signals: typing.List[AnalyzerSourceInfo]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
