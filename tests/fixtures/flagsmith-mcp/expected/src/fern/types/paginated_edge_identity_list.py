

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .edge_identity import EdgeIdentity


class PaginatedEdgeIdentityList(UniversalBaseModel):
    last_evaluated_key: typing.Optional[str] = None
    results: typing.List[EdgeIdentity]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
