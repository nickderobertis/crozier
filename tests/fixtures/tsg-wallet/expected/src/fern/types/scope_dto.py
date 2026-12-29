

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .presentation_definition import PresentationDefinition


class ScopeDto(UniversalBaseModel):
    id: str
    alias: str
    discriminator: str
    description: str
    presentation_definition: typing_extensions.Annotated[
        PresentationDefinition,
        FieldMetadata(alias="presentationDefinition"),
        pydantic.Field(alias="presentationDefinition"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ScopeDto)
