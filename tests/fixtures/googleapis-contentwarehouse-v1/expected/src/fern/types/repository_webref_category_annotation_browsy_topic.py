

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RepositoryWebrefCategoryAnnotationBrowsyTopic(UniversalBaseModel):
    """
    Experimental scores for browsy topics, see * go/example-docs-with-implicit-fashion-styles * go/browsy-entities
    """

    confidence: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
