

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_arg_path import KnowledgeAnswersIntentQueryArgPath


class KnowledgeAnswersIntentQueryCoreference(UniversalBaseModel):
    """
    A message representing a coreferenced value defined elsewhere in the meaning struct.
    """

    arg_path: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgPath],
        FieldMetadata(alias="argPath"),
        pydantic.Field(
            alias="argPath",
            description="A coreference is represented by an argument path starting from the root of the whole tree to the referenced value.",
        ),
    ] = None
    """
    A coreference is represented by an argument path starting from the root of the whole tree to the referenced value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
