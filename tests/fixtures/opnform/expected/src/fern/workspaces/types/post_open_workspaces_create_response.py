

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.workspace import Workspace


class PostOpenWorkspacesCreateResponse(UniversalBaseModel):
    message: typing.Optional[str] = None
    workspace_id: typing.Optional[float] = None
    workspace: typing.Optional[Workspace] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
