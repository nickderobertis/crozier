

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .embedding_configuration_settings import EmbeddingConfigurationSettings
from .embedding_issue import EmbeddingIssue
from .embedding_progress import EmbeddingProgress
from .embedding_status import EmbeddingStatus
from .model_public import ModelPublic


class EmbeddingConfiguration(UniversalBaseModel):
    created_at: dt.datetime
    id: str
    initial_scan_complete: typing.Optional[bool] = None
    issues: typing.Optional[typing.List[EmbeddingIssue]] = None
    last_error_code: typing.Optional[str] = None
    managed_schema: typing.Optional[str] = None
    managed_table: str
    model: ModelPublic
    progress: typing.Optional[EmbeddingProgress] = None
    project_id: str
    run_requested: typing.Optional[bool] = None
    settings: EmbeddingConfigurationSettings
    status: EmbeddingStatus
    updated_at: dt.datetime
    version: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
