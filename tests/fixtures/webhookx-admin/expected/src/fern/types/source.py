

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metadata import Metadata
from .rate_limit import RateLimit
from .source_config import SourceConfig
from .source_type import SourceType


class Source(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    enabled: typing.Optional[bool] = None
    type: typing.Optional[SourceType] = None
    config: SourceConfig
    async_: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="async"),
        pydantic.Field(alias="async", description="Whether to ingest events asynchronously through the queue"),
    ] = None
    """
    Whether to ingest events asynchronously through the queue
    """

    metadata: typing.Optional[Metadata] = None
    rate_limit: typing.Optional[RateLimit] = None
    created_at: typing.Optional[int] = None
    updated_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
