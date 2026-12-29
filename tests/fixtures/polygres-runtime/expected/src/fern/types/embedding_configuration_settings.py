

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chunking import Chunking
from .processing_mode import ProcessingMode


class EmbeddingConfigurationSettings(UniversalBaseModel):
    """
    Persisted settings, including operator-managed processing limits.
    """

    batch_size: typing.Optional[int] = None
    chunking: typing.Optional[Chunking] = None
    confirm_original_model: typing.Optional[bool] = None
    dimensions: int
    existing_vector_column: typing.Optional[str] = None
    mode: typing.Optional[ProcessingMode] = None
    model_id: str
    name: str
    source_key_columns: typing.List[str]
    source_schema: str
    source_table: str
    source_text_column: str
    use_credits: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
