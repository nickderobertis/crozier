

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deployment_manifest import DeploymentManifest


class DeployExportInfo(UniversalBaseModel):
    download_url: str
    export_id: str
    filename: str
    manifest: DeploymentManifest
    size_bytes: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
