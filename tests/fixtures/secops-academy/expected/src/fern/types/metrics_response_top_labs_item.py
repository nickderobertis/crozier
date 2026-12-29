

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MetricsResponseTopLabsItem(UniversalBaseModel):
    lab_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="labId"), pydantic.Field(alias="labId")
    ] = None
    lab_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="labTitle"), pydantic.Field(alias="labTitle")
    ] = None
    attempts: typing.Optional[int] = None
    success_rate: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="successRate"), pydantic.Field(alias="successRate")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
