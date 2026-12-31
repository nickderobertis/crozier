

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.media_artifact_set_id import MediaArtifactSetId
from ...types.workflow_revision import WorkflowRevision


class RemoveWorkflowHostedImagesRequestMedia(UniversalBaseModel):
    id: typing.Optional[MediaArtifactSetId] = pydantic.Field(default=None)
    """
    Server supplied from the {mediaId} path parameter; compatibility values are accepted but ignored.
    """

    revision: WorkflowRevision

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
