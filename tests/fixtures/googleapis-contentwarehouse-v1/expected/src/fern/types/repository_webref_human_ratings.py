

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_annotation_ratings import RepositoryWebrefAnnotationRatings


class RepositoryWebrefHumanRatings(UniversalBaseModel):
    annotation_ratings: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefAnnotationRatings],
        FieldMetadata(alias="annotationRatings"),
        pydantic.Field(alias="annotationRatings"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
