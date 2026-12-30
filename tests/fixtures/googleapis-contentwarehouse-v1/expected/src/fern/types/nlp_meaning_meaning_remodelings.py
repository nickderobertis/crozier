

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_meaning_meaning_remodeling import NlpMeaningMeaningRemodeling


class NlpMeaningMeaningRemodelings(UniversalBaseModel):
    """
    This proto will be added as a field to part of a schema to indicate it is being remodeled.
    """

    remodeling: typing.Optional[typing.List[NlpMeaningMeaningRemodeling]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
