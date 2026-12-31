

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .canonical_category import CanonicalCategory
from .release_workflow_upload_external_i_ds import ReleaseWorkflowUploadExternalIDs
from .release_workflow_upload_metadata import ReleaseWorkflowUploadMetadata
from .release_workflow_upload_playlist import ReleaseWorkflowUploadPlaylist
from .release_workflow_upload_release_name import ReleaseWorkflowUploadReleaseName


class ReleaseWorkflowUploadFacts(UniversalBaseModel):
    category: typing.Optional[CanonicalCategory] = None
    external_ids: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadExternalIDs],
        FieldMetadata(alias="externalIds"),
        pydantic.Field(alias="externalIds"),
    ] = None
    metadata: typing.Optional[ReleaseWorkflowUploadMetadata] = None
    playlist: typing.Optional[ReleaseWorkflowUploadPlaylist] = None
    release_name: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadReleaseName],
        FieldMetadata(alias="releaseName"),
        pydantic.Field(alias="releaseName"),
    ] = None
    source_lookup: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceLookup"), pydantic.Field(alias="sourceLookup")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
