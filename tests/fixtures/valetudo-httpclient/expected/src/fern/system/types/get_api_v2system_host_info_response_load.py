

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2SystemHostInfoResponseLoad(UniversalBaseModel):
    f_1: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="1"),
        pydantic.Field(alias="1", description="Normalized system load in the last minute"),
    ] = None
    """
    Normalized system load in the last minute
    """

    f_5: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="5"),
        pydantic.Field(alias="5", description="Normalized system load in the last 5 minutes"),
    ] = None
    """
    Normalized system load in the last 5 minutes
    """

    f_15: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="15"),
        pydantic.Field(alias="15", description="Normalized system load in the last 15 minutes"),
    ] = None
    """
    Normalized system load in the last 15 minutes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
