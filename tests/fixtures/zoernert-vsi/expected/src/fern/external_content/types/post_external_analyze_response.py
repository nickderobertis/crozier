

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .post_external_analyze_response_sources_item import PostExternalAnalyzeResponseSourcesItem


class PostExternalAnalyzeResponse(UniversalBaseModel):
    analysis: typing.Optional[str] = pydantic.Field(default=None)
    """
    Main analysis content
    """

    sources: typing.Optional[typing.List[PostExternalAnalyzeResponseSourcesItem]] = None
    analysis_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="analysisType"), pydantic.Field(alias="analysisType")
    ] = None
    analyzed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="analyzedAt"), pydantic.Field(alias="analyzedAt")
    ] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
