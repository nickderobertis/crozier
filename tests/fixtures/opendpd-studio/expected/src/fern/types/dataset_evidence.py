

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dataset_evidence_split import DatasetEvidenceSplit


class DatasetEvidence(UniversalBaseModel):
    dataset_id: str
    n_samples: typing.Optional[int] = None
    preprocessing_version: str
    processed_sha256: typing.Optional[str] = None
    raw_sha256: typing.Optional[str] = None
    split: DatasetEvidenceSplit
    split_version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
