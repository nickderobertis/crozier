

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_actions_news_provider_annotation_data_provider import QualityActionsNewsProviderAnnotationDataProvider


class QualityActionsNewsProviderAnnotationData(UniversalBaseModel):
    """
    Aqua annotation data for news provider. This proto is added as an extension to NimbleAnnotationData.semantics_proto for nimble annotation.
    """

    providers: typing.Optional[typing.List[QualityActionsNewsProviderAnnotationDataProvider]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
