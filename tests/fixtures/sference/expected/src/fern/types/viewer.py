

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .viewer_role import ViewerRole
from .viewer_scope import ViewerScope


class Viewer(UniversalBaseModel):
    user_id: str
    email: str
    role: ViewerRole
    is_department_head: typing.Optional[bool] = None
    department_id: typing.Optional[str] = None
    scope: ViewerScope

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
