

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workspace_settings_language import WorkspaceSettingsLanguage


class WorkspaceSettings(UniversalBaseModel):
    """
    Stored as ``<workspace>/settings.json``; ``language`` None uses the English UI default.
    """

    language: typing.Optional[WorkspaceSettingsLanguage] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
