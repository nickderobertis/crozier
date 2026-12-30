

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preferences_patch_sharing_mode import PreferencesPatchSharingMode


class PreferencesPatchSharing(UniversalBaseModel):
    mode: typing.Optional[PreferencesPatchSharingMode] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
