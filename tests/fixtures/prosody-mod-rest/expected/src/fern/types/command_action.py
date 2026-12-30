

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .command_action_actions import CommandActionActions
from .command_action_note import CommandActionNote
from .dataform import Dataform
from .formdata import Formdata


class CommandAction(UniversalBaseModel):
    data: typing.Optional[Formdata] = None
    action: typing.Optional[str] = None
    note: typing.Optional[CommandActionNote] = None
    form: typing.Optional[Dataform] = None
    sessionid: typing.Optional[str] = None
    status: typing.Optional[str] = None
    node: typing.Optional[str] = None
    actions: typing.Optional[CommandActionActions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
