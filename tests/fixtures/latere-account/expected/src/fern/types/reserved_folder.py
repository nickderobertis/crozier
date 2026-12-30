

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .reserved_folder_children import ReservedFolderChildren
from .reserved_folder_readers import ReservedFolderReaders


class ReservedFolder(UniversalBaseModel):
    children: ReservedFolderChildren = pydantic.Field()
    """
    What a folder directly inside is named after: a conversation's id, a project's id, or, for memory, `you` and `projects`, which holds one folder per project.
    """

    label: str = pydantic.Field()
    """
    What a client calls the folder.
    """

    name: str = pydantic.Field()
    """
    The folder's name at the top of a space: its path is `files/<name>`.
    """

    readers: ReservedFolderReaders = pydantic.Field()
    """
    Who reads inside one of those folders: everyone who reads the space, or the people who read the conversation it is named after.
    """

    trash: bool = pydantic.Field()
    """
    Whether a delete inside goes to the trash.
    """

    versions: bool = pydantic.Field()
    """
    Whether a file inside keeps its earlier versions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
