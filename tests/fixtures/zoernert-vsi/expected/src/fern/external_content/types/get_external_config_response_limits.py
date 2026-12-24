

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetExternalConfigResponseLimits(UniversalBaseModel):
    max_search_results: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxSearchResults"), pydantic.Field(alias="maxSearchResults")
    ] = None
    max_analysis_sources: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxAnalysisSources"), pydantic.Field(alias="maxAnalysisSources")
    ] = None
    request_timeout: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="requestTimeout"), pydantic.Field(alias="requestTimeout")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
