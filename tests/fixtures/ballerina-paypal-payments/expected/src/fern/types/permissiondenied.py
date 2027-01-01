

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .permissiondenied_description import PermissiondeniedDescription
from .permissiondenied_issue import PermissiondeniedIssue


class Permissiondenied(UniversalBaseModel):
    issue: typing.Optional[PermissiondeniedIssue] = None
    description: typing.Optional[PermissiondeniedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
