

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .safesearch_image_offensive_annotation import SafesearchImageOffensiveAnnotation


class SafesearchInternalImageSignals(UniversalBaseModel):
    """
    A proto that stores SafeSearch internal signals that are not exported to clients.
    """

    image_entities_violence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="imageEntitiesViolenceScore"),
        pydantic.Field(alias="imageEntitiesViolenceScore"),
    ] = None
    offensive_annotation: typing_extensions.Annotated[
        typing.Optional[SafesearchImageOffensiveAnnotation],
        FieldMetadata(alias="offensiveAnnotation"),
        pydantic.Field(alias="offensiveAnnotation"),
    ] = None
    starburst_porn_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="starburstPornScore"),
        pydantic.Field(
            alias="starburstPornScore",
            description="Additional SafeSearch signals that are used to compute final scores.",
        ),
    ] = None
    """
    Additional SafeSearch signals that are used to compute final scores.
    """

    starburst_violence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="starburstViolenceScore"),
        pydantic.Field(alias="starburstViolenceScore"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
