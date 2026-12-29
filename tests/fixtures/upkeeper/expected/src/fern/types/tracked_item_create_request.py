

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class TrackedItemCreateRequest(UniversalBaseModel):
    name: str
    location: typing.Optional[str] = None
    notes: typing.Optional[str] = None
    attributes: "JsonDictInput"
    slug: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .json_dict_input import JsonDictInput
from .json_value_input import JsonValueInput

update_forward_refs(TrackedItemCreateRequest, JsonDictInput=JsonDictInput, JsonValueInput=JsonValueInput)
