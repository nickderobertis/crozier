

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .collection_group import CollectionGroup


class PresetGroup(UniversalBaseModel):
    preset_id: str
    preset_name: str
    preset_subject: str
    preset_topic: typing.Optional[str] = None
    collections: typing.List[CollectionGroup]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
