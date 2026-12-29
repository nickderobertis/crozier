

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .action import Action
from .change_model import ChangeModel


class PermissionsBoundaryChangeModel(ChangeModel):
    arn: str
    action: Action

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
