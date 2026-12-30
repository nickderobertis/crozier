

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudContentwarehouseV1RemoveFromFolderAction(UniversalBaseModel):
    """
    Represents the action responsible for remove a document from a specific folder.
    """

    condition: typing.Optional[str] = pydantic.Field(default=None)
    """
    Condition of the action to be executed.
    """

    folder: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the folder under which new document is to be added. Format: projects/{project_number}/locations/{location}/documents/{document_id}.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
