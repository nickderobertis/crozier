

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .config_experimental_hook_file_edited_value_item import ConfigExperimentalHookFileEditedValueItem
from .config_experimental_hook_session_completed_item import ConfigExperimentalHookSessionCompletedItem


class ConfigExperimentalHook(UniversalBaseModel):
    file_edited: typing.Optional[typing.Dict[str, typing.List[ConfigExperimentalHookFileEditedValueItem]]] = None
    session_completed: typing.Optional[typing.List[ConfigExperimentalHookSessionCompletedItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
