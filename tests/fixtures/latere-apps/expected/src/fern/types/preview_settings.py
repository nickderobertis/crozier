

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preview_settings_visibility import PreviewSettingsVisibility


class PreviewSettings(UniversalBaseModel):
    visibility: PreviewSettingsVisibility = pydantic.Field()
    """
    Who opens the app's previews. `private`, the default: the people who may open the app when it is private, each after signing in, whatever the app's visibility is. `inherit`: the previews have the app's visibility.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
