

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudContentwarehouseV1AddToFolderAction(UniversalBaseModel):
    """
    Represents the action responsible for adding document under a folder.
    """

    folders: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Names of the folder under which new document is to be added. Format: projects/{project_number}/locations/{location}/documents/{document_id}.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
