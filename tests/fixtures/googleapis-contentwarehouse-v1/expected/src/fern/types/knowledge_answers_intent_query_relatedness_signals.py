

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQueryRelatednessSignals(UniversalBaseModel):
    """
    Relatedness Matrix signals for FunctionCall Arguments.
    """

    query_popularity: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="queryPopularity"), pydantic.Field(alias="queryPopularity")
    ] = None
    youtube_views: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="youtubeViews"), pydantic.Field(alias="youtubeViews")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
