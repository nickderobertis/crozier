

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ClassifierPornSiteViolenceStats(UniversalBaseModel):
    """
    Next ID: 6
    """

    mean_final_violence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="meanFinalViolenceScore"),
        pydantic.Field(alias="meanFinalViolenceScore"),
    ] = None
    number_of_images: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="numberOfImages"), pydantic.Field(alias="numberOfImages")
    ] = None
    number_of_videos: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="numberOfVideos"), pydantic.Field(alias="numberOfVideos")
    ] = None
    video_violence_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="videoViolenceScore"), pydantic.Field(alias="videoViolenceScore")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
