

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_upload_dvd_menus import ReleaseWorkflowUploadDvdMenus
from .release_workflow_upload_screenshots import ReleaseWorkflowUploadScreenshots


class ReleaseWorkflowUploadMedia(UniversalBaseModel):
    dvd_menus: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadDvdMenus],
        FieldMetadata(alias="dvdMenus"),
        pydantic.Field(alias="dvdMenus"),
    ] = None
    screenshots: typing.Optional[ReleaseWorkflowUploadScreenshots] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
