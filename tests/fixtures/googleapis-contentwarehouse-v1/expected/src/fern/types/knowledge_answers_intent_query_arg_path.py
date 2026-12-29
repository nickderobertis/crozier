

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .knowledge_answers_intent_query_arg_path_component import KnowledgeAnswersIntentQueryArgPathComponent


class KnowledgeAnswersIntentQueryArgPath(UniversalBaseModel):
    components: typing.Optional[typing.List[KnowledgeAnswersIntentQueryArgPathComponent]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
