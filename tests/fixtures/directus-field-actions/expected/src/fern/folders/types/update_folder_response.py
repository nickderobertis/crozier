

from __future__ import annotations

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class UpdateFolderResponse(UniversalBaseModel):
    data: typing.Optional["Folders"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from ...types.folders import Folders
from ...types.folders_parent import FoldersParent

update_forward_refs(UpdateFolderResponse, Folders=Folders, FoldersParent=FoldersParent)
