

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .diff_diff_collections_item import DiffDiffCollectionsItem
from .diff_diff_fields_item import DiffDiffFieldsItem
from .diff_diff_relations_item import DiffDiffRelationsItem


class DiffDiff(UniversalBaseModel):
    collections: typing.Optional[typing.List[DiffDiffCollectionsItem]] = None
    fields: typing.Optional[typing.List[DiffDiffFieldsItem]] = None
    relations: typing.Optional[typing.List[DiffDiffRelationsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
