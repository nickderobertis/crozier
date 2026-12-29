

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dataset_source_kind import DatasetSourceKind


class PackageDataset(UniversalBaseModel):
    builtin_name: typing.Optional[str] = None
    dataset_id: str
    how_to_obtain: str
    included: bool
    preprocessing_version: str
    raw_sha256: typing.Optional[str] = None
    source_kind: DatasetSourceKind
    split_version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
