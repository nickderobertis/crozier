

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .release_workflow_upload_numeric_id import ReleaseWorkflowUploadNumericId
from .release_workflow_upload_string_id import ReleaseWorkflowUploadStringId


class ReleaseWorkflowUploadExternalIDs(UniversalBaseModel):
    imdb: typing.Optional[ReleaseWorkflowUploadStringId] = None
    mal: typing.Optional[ReleaseWorkflowUploadNumericId] = None
    tmdb: typing.Optional[ReleaseWorkflowUploadNumericId] = None
    tvdb: typing.Optional[ReleaseWorkflowUploadNumericId] = None
    tvmaze: typing.Optional[ReleaseWorkflowUploadNumericId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
