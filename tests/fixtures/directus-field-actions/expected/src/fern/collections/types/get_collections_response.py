

from __future__ import annotations

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class GetCollectionsResponse(UniversalBaseModel):
    data: typing.Optional[typing.List["Collections"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from ...types.collections import Collections
from ...types.collections_group import CollectionsGroup

update_forward_refs(GetCollectionsResponse, Collections=Collections, CollectionsGroup=CollectionsGroup)
