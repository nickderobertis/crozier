

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analyzer_dataset_kind import AnalyzerDatasetKind
from .analyzer_source_info import AnalyzerSourceInfo


class AnalyzerDataset(UniversalBaseModel):
    dataset_id: str
    download_url: typing.Optional[str] = None
    kind: AnalyzerDatasetKind
    name: str
    signals: typing.List[AnalyzerSourceInfo]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
