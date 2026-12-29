

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_semantic_parsing_models_media_quantification_lexical import NlpSemanticParsingModelsMediaQuantificationLexical


class NlpSemanticParsingModelsMediaQuantification(UniversalBaseModel):
    """
    The quantification of device(s) in the query. For example, "three speakers", "all TVs", etc. Usually, we should have either lexical field or number field. However, there are some special words which we will set both fields. For example, "all 3" will have the semantic: {lexical=ALL, number=3}. Note that "both" is simply modeled as {lexical=ALL}.
    """

    lexical: typing.Optional[NlpSemanticParsingModelsMediaQuantificationLexical] = None
    number: typing.Optional[int] = pydantic.Field(default=None)
    """
    Numerical quantification. E.g., "three speakers".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
