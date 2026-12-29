

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_similarity_settings_embedding_model import CustomSimilaritySettingsEmbeddingModel
from .custom_similarity_settings_field import CustomSimilaritySettingsField
from .custom_similarity_settings_rule import CustomSimilaritySettingsRule


class CustomSimilaritySettings(UniversalBaseModel):
    field: typing.Optional[CustomSimilaritySettingsField] = None
    rule: typing.Optional[CustomSimilaritySettingsRule] = None
    value: typing.Optional[str] = None
    threshold: typing.Optional[float] = None
    embedding_model: typing.Optional[CustomSimilaritySettingsEmbeddingModel] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
