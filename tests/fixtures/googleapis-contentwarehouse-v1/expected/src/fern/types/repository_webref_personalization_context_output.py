

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_personalization_context_output_type import RepositoryWebrefPersonalizationContextOutputType


class RepositoryWebrefPersonalizationContextOutput(UniversalBaseModel):
    """
    Key-Value-like message to store values associated with a personalization type. Next id: 3
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score corresponding to some kind of biasing strength which was applied. The exact semantics of this score is subject to further changes. Don't make assumptions about specific values or ranges. Values > 0 represents that a boost was applied. Values < 0 represents that a penalty was appled.
    """

    type: typing.Optional[RepositoryWebrefPersonalizationContextOutputType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
