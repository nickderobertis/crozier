

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_annotations_geo_topicality_score_type import RepositoryAnnotationsGeoTopicalityScoreType


class RepositoryAnnotationsGeoTopicalityScore(UniversalBaseModel):
    raw_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="rawScore"), pydantic.Field(alias="rawScore")
    ] = None
    type: typing.Optional[RepositoryAnnotationsGeoTopicalityScoreType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
