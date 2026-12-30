

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_meaning_meaning_remodelings import NlpMeaningMeaningRemodelings


class NlpMeaningSemanticTypeNameMeaningRemodelings(UniversalBaseModel):
    """
    Associates remodeling data with a semantic type name.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Semantic type name.
    """

    remodelings: typing.Optional[NlpMeaningMeaningRemodelings] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
