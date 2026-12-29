

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .catalog_dataset import CatalogDataset
from .dataset_publication_contact_email import DatasetPublicationContactEmail
from .dataset_publication_status import DatasetPublicationStatus
from .file_ref import FileRef


class DatasetPublication(UniversalBaseModel):
    branch: str
    catalog: CatalogDataset
    commit_sha: typing.Optional[str] = None
    consent_at: typing.Optional[dt.datetime] = None
    contact_email: typing.Optional[DatasetPublicationContactEmail] = None
    created_at: typing.Optional[dt.datetime] = None
    dataset_id: str
    directory: str
    error: typing.Optional[str] = None
    files: typing.List[FileRef]
    package_sha256: str
    publication_id: str
    pull_request_state: typing.Optional[str] = None
    pull_request_url: typing.Optional[str] = None
    repository: typing.Optional[str] = None
    source_manifest_sha256: str
    status: typing.Optional[DatasetPublicationStatus] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
