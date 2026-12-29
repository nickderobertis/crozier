

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .format import Format
from .input_descriptor import InputDescriptor


class PresentationDefinition(UniversalBaseModel):
    id: str
    input_descriptors: typing.List[InputDescriptor]
    name: typing.Optional[str] = None
    purpose: typing.Optional[str] = None
    format: typing.Optional[Format] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(PresentationDefinition)
