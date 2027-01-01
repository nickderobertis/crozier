

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .relations import Relations


class Schema(UniversalBaseModel):
    version: typing.Optional[int] = None
    directus: typing.Optional[str] = None
    vendor: typing.Optional[str] = None
    collections: typing.Optional[typing.List["Collections"]] = None
    fields: typing.Optional[typing.List["Fields"]] = None
    relations: typing.Optional[typing.List[Relations]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .collections import Collections
from .collections_group import CollectionsGroup
from .fields import Fields
from .fields_group import FieldsGroup

update_forward_refs(
    Schema, Collections=Collections, CollectionsGroup=CollectionsGroup, Fields=Fields, FieldsGroup=FieldsGroup
)
