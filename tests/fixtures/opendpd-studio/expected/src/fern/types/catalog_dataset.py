

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .catalog_dataset_format import CatalogDatasetFormat
from .catalog_dataset_license import CatalogDatasetLicense
from .dataset_origin import DatasetOrigin
from .file_ref import FileRef
from .signal_spec import SignalSpec
from .split_spec import SplitSpec


class CatalogDataset(UniversalBaseModel):
    attribution: str
    data: FileRef
    dataset_id: str
    description: str
    display_name: str
    format: typing.Optional[CatalogDatasetFormat] = None
    license: CatalogDatasetLicense
    n_samples: int
    origin: DatasetOrigin
    signal: SignalSpec
    simulation: typing.Optional[typing.Dict[str, typing.Any]] = None
    source_raw_sha256: str
    split: SplitSpec

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
