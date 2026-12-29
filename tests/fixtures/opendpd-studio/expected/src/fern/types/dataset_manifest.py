

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dataset_capture import DatasetCapture
from .dataset_origin import DatasetOrigin
from .dataset_source import DatasetSource
from .dataset_version import DatasetVersion
from .file_ref import FileRef
from .signal_spec import SignalSpec
from .split_spec import SplitSpec


class DatasetManifest(UniversalBaseModel):
    captures: typing.Optional[typing.List[DatasetCapture]] = None
    columns: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    dataset_id: str
    display_name: str
    files: typing.Optional[typing.List[FileRef]] = None
    n_samples: typing.Optional[int] = None
    notes: typing.Optional[str] = None
    origin: DatasetOrigin
    parent_dataset_id: typing.Optional[str] = None
    preprocessing_version: typing.Optional[str] = None
    raw_sha256: typing.Optional[str] = None
    schema_version: typing.Optional[int] = None
    signal: typing.Optional[SignalSpec] = None
    simulation: typing.Optional[typing.Dict[str, typing.Any]] = None
    source: DatasetSource
    split: SplitSpec
    versions: typing.Optional[typing.List[DatasetVersion]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
