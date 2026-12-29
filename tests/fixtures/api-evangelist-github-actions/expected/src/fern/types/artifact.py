

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .artifact_workflow_run import ArtifactWorkflowRun


class Artifact(UniversalBaseModel):
    id: typing.Optional[int] = None
    node_id: typing.Optional[str] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the artifact.
    """

    size_in_bytes: typing.Optional[int] = pydantic.Field(default=None)
    """
    The size in bytes of the artifact.
    """

    url: typing.Optional[str] = None
    archive_download_url: typing.Optional[str] = None
    expired: typing.Optional[bool] = None
    created_at: typing.Optional[dt.datetime] = None
    expires_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    workflow_run: typing.Optional[ArtifactWorkflowRun] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
