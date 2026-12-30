

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_sherlock_knex_annotation_item import QualitySherlockKnexAnnotationItem


class QualitySherlockKnexAnnotation(UniversalBaseModel):
    item: typing.Optional[typing.List[QualitySherlockKnexAnnotationItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
