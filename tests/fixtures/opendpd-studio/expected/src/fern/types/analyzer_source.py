

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analyzer_source_kind import AnalyzerSourceKind
from .analyzer_source_role import AnalyzerSourceRole


class AnalyzerSource(UniversalBaseModel):
    kind: AnalyzerSourceKind
    role: typing.Optional[AnalyzerSourceRole] = None
    source_id: str
    version: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
