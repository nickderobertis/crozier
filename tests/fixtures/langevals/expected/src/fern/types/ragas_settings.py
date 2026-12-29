

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ragas_settings_embeddings_model import RagasSettingsEmbeddingsModel
from .ragas_settings_model import RagasSettingsModel


class RagasSettings(UniversalBaseModel):
    model: typing.Optional[RagasSettingsModel] = pydantic.Field(default=None)
    """
    The model to use for evaluation.
    """

    embeddings_model: typing.Optional[RagasSettingsEmbeddingsModel] = pydantic.Field(default=None)
    """
    The model to use for embeddings.
    """

    max_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of tokens allowed for evaluation, a too high number can be costly. Entries above this amount will be skipped.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
