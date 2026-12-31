

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_taxonomy_entry_severity import ErrorTaxonomyEntrySeverity
from .error_taxonomy_entry_stage import ErrorTaxonomyEntryStage


class ErrorTaxonomyEntry(UniversalBaseModel):
    namespace: str
    category: str
    code: str
    severity: ErrorTaxonomyEntrySeverity
    stage: ErrorTaxonomyEntryStage
    http_status: typing.Optional[int] = None
    grpc_status: typing.Optional[int] = None
    suggested_action: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
