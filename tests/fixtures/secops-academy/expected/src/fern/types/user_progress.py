

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_progress_labs_progress_item import UserProgressLabsProgressItem


class UserProgress(UniversalBaseModel):
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    total_points: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalPoints"),
        pydantic.Field(alias="totalPoints", description="Puntos de defensa acumulados."),
    ] = None
    """
    Puntos de defensa acumulados.
    """

    completed_labs: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="completedLabs"), pydantic.Field(alias="completedLabs")
    ] = None
    total_labs: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalLabs"), pydantic.Field(alias="totalLabs")
    ] = None
    progress_percentage: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="progressPercentage"),
        pydantic.Field(alias="progressPercentage", description="Porcentaje de laboratorios completados."),
    ] = None
    """
    Porcentaje de laboratorios completados.
    """

    badges_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="badgesCount"), pydantic.Field(alias="badgesCount")
    ] = None
    labs_progress: typing_extensions.Annotated[
        typing.Optional[typing.List[UserProgressLabsProgressItem]],
        FieldMetadata(alias="labsProgress"),
        pydantic.Field(alias="labsProgress"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
