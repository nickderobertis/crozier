

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_upload_description_override import ReleaseWorkflowUploadDescriptionOverride


class ReleaseWorkflowUploadDescriptions(UniversalBaseModel):
    overrides: typing.Optional[typing.List[ReleaseWorkflowUploadDescriptionOverride]] = None
    template_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="templateVersion"), pydantic.Field(alias="templateVersion")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
