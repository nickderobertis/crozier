

from __future__ import annotations

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class GetCollectionFieldResponse(UniversalBaseModel):
    data: typing.Optional["Fields"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from ...types.fields import Fields
from ...types.fields_group import FieldsGroup

update_forward_refs(GetCollectionFieldResponse, Fields=Fields, FieldsGroup=FieldsGroup)
