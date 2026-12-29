

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lab_summary_difficulty import LabSummaryDifficulty


class LabSummary(UniversalBaseModel):
    id: typing.Optional[str] = None
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    category: typing.Optional[str] = None
    owasp_ref: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="owaspRef"),
        pydantic.Field(alias="owaspRef", description="Referencia al OWASP Top 10"),
    ] = None
    """
    Referencia al OWASP Top 10
    """

    difficulty: typing.Optional[LabSummaryDifficulty] = None
    points: typing.Optional[int] = pydantic.Field(default=None)
    """
    Puntos de defensa otorgados al completar el laboratorio.
    """

    completed_by_user: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="completedByUser"),
        pydantic.Field(
            alias="completedByUser", description="Indica si el usuario autenticado ya completó este laboratorio."
        ),
    ] = None
    """
    Indica si el usuario autenticado ya completó este laboratorio.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
