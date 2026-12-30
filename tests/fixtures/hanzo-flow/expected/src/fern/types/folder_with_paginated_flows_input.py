

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .folder_read import FolderRead
from .page_flow_input import PageFlowInput


class FolderWithPaginatedFlowsInput(UniversalBaseModel):
    folder: FolderRead
    flows: PageFlowInput

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
