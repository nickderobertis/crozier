

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .master_profile_language_item_fluency import MasterProfileLanguageItemFluency


class MasterProfileLanguageItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    language: typing.Optional[str] = None
    fluency: typing.Optional[MasterProfileLanguageItemFluency] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
