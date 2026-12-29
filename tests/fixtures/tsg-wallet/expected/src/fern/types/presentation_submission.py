

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class PresentationSubmission(UniversalBaseModel):
    id: str
    definition_id: str
    descriptor_map: typing.List["DescriptorMap"]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .descriptor_map import DescriptorMap

update_forward_refs(PresentationSubmission, DescriptorMap=DescriptorMap)
