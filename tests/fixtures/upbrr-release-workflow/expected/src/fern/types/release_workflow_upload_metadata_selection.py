

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_upload_facts import ReleaseWorkflowUploadFacts


class ReleaseWorkflowUploadMetadataSelection(UniversalBaseModel):
    facts: typing.Optional[ReleaseWorkflowUploadFacts] = None
    selected_values: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="selectedValues"), pydantic.Field(alias="selectedValues")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
