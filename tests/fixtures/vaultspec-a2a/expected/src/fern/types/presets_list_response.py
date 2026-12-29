

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preset_summary import PresetSummary
from .presets_list_response_api_version import PresetsListResponseApiVersion


class PresetsListResponse(UniversalBaseModel):
    """
    List of available team presets.
    """

    api_version: typing.Optional[PresetsListResponseApiVersion] = None
    presets: typing.Optional[typing.List[PresetSummary]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
