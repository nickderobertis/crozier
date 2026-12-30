

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .package_dataset import PackageDataset
from .package_file import PackageFile
from .package_manifest_kind import PackageManifestKind
from .package_reference import PackageReference
from .software_provenance import SoftwareProvenance
from .task_type import TaskType


class PackageManifest(UniversalBaseModel):
    config_sha256: str
    created_at: typing.Optional[dt.datetime] = None
    dataset: PackageDataset
    files: typing.Optional[typing.List[PackageFile]] = None
    kind: PackageManifestKind
    metric_profile_id: typing.Optional[str] = None
    missing: typing.Optional[typing.List[str]] = None
    opendpd_version: str
    package_version: typing.Optional[int] = None
    redaction: typing.Optional[typing.List[str]] = None
    references: typing.Optional[typing.List[PackageReference]] = None
    reproduction: typing.Optional[typing.Dict[str, str]] = None
    result_id: typing.Optional[str] = None
    retraining_note: str
    run_id: str
    schema_version: typing.Optional[int] = None
    seed: int
    software: SoftwareProvenance
    task: TaskType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
