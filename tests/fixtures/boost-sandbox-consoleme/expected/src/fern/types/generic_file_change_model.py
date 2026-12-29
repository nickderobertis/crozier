

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .action import Action
from .change_model import ChangeModel
from .generic_file_change_model_encoding import GenericFileChangeModelEncoding


class GenericFileChangeModel(ChangeModel):
    action: typing.Optional[Action] = None
    policy: typing.Optional[str] = None
    old_policy: typing.Optional[str] = None
    encoding: typing.Optional[GenericFileChangeModelEncoding] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
