

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .code_reference_detail import CodeReferenceDetail
from .vcs_provider_enum import VcsProviderEnum


class FeatureFlagCodeReferencesRepositorySummary(UniversalBaseModel):
    repository_url: str
    vcs_provider: VcsProviderEnum
    revision: str
    last_successful_repository_scanned_at: dt.datetime
    last_feature_found_at: typing.Optional[dt.datetime] = None
    code_references: typing.List[CodeReferenceDetail]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
