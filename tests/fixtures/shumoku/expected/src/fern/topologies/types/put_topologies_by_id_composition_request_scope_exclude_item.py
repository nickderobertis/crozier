

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .put_topologies_by_id_composition_request_scope_exclude_item_attr import (
    PutTopologiesByIdCompositionRequestScopeExcludeItemAttr,
)


class PutTopologiesByIdCompositionRequestScopeExcludeItem(UniversalBaseModel):
    attr: PutTopologiesByIdCompositionRequestScopeExcludeItemAttr
    value: str
    key: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
