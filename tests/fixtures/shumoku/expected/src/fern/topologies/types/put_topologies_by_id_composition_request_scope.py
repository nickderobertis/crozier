

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .put_topologies_by_id_composition_request_scope_exclude_item import (
    PutTopologiesByIdCompositionRequestScopeExcludeItem,
)
from .put_topologies_by_id_composition_request_scope_include_item import (
    PutTopologiesByIdCompositionRequestScopeIncludeItem,
)


class PutTopologiesByIdCompositionRequestScope(UniversalBaseModel):
    include: typing.Optional[typing.List[PutTopologiesByIdCompositionRequestScopeIncludeItem]] = None
    exclude: typing.Optional[typing.List[PutTopologiesByIdCompositionRequestScopeExcludeItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
