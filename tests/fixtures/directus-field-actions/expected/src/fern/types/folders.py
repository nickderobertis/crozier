

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class Folders(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the folder.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the folder.
    """

    parent: typing.Optional["FoldersParent"] = pydantic.Field(default=None)
    """
    Unique identifier of the parent folder. This allows for nested folders.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .folders_parent import FoldersParent

update_forward_refs(Folders, FoldersParent=FoldersParent)
