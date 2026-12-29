

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_collection_vector_index_status import ContextCollectionVectorIndexStatus
from .context_collection_vector_vector_type_owner import ContextCollectionVectorVectorTypeOwner
from .context_index_kind import ContextIndexKind
from .context_metric import ContextMetric


class ContextCollectionVector(UniversalBaseModel):
    column_name: str
    created_at: dt.datetime
    dimensions: int
    id: str
    index_kind: ContextIndexKind
    index_name: typing.Optional[str] = None
    index_status: ContextCollectionVectorIndexStatus
    is_default: bool
    last_error_code: typing.Optional[str] = None
    last_error_stage: typing.Optional[str] = None
    metric: ContextMetric
    name: str
    owns_index: bool
    owns_vector_column: bool
    updated_at: dt.datetime
    vector_type_owner: typing.Optional[ContextCollectionVectorVectorTypeOwner] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
