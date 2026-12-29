

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .social_personalization_knex_annotation_item import SocialPersonalizationKnexAnnotationItem


class SocialPersonalizationKnexAnnotation(UniversalBaseModel):
    item: typing.Optional[typing.List[SocialPersonalizationKnexAnnotationItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
