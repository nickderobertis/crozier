

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_actions_app_understanding_category_category import QualityActionsAppUnderstandingCategoryCategory


class QualityActionsAppUnderstandingCategory(UniversalBaseModel):
    """
    Category that this app falls into.
    """

    category: typing.Optional[QualityActionsAppUnderstandingCategoryCategory] = None
    confidence: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
