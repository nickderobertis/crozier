

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metrics_response_top_labs_item import MetricsResponseTopLabsItem


class MetricsResponse(UniversalBaseModel):
    total_users: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalUsers"), pydantic.Field(alias="totalUsers")
    ] = None
    total_labs: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalLabs"), pydantic.Field(alias="totalLabs")
    ] = None
    total_attempts: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalAttempts"), pydantic.Field(alias="totalAttempts")
    ] = None
    completed_attempts: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="completedAttempts"), pydantic.Field(alias="completedAttempts")
    ] = None
    success_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="successRate"),
        pydantic.Field(alias="successRate", description="Porcentaje de intentos correctos sobre el total."),
    ] = None
    """
    Porcentaje de intentos correctos sobre el total.
    """

    top_labs: typing_extensions.Annotated[
        typing.Optional[typing.List[MetricsResponseTopLabsItem]],
        FieldMetadata(alias="topLabs"),
        pydantic.Field(alias="topLabs", description="Los 5 laboratorios con más intentos."),
    ] = None
    """
    Los 5 laboratorios con más intentos.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
