

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .nlp_semantic_parsing_models_person_person import NlpSemanticParsingModelsPersonPerson


class QualityQrewriteContactCalendarName(UniversalBaseModel):
    contact: typing.Optional[NlpSemanticParsingModelsPersonPerson] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(QualityQrewriteContactCalendarName)
