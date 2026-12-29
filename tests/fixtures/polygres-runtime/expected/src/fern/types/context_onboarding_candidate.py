

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_metric import ContextMetric


class ContextOnboardingCandidate(UniversalBaseModel):
    dimensions: int
    embedding_column: str
    is_default: bool
    metric: ContextMetric
    name: str
    row_id_column: str
    schema_name: str
    table_name: str
    vector_configuration_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
