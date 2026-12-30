

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_collection import ContextCollection
from .deletion_plan import DeletionPlan


class CollectionGetResponse(UniversalBaseModel):
    collection: ContextCollection
    deletion_plan: DeletionPlan
    request_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
