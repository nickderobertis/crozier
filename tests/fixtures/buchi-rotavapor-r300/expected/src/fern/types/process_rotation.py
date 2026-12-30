

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProcessRotation(UniversalBaseModel):
    """
    Rotation related parameters
    """

    set_: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="set"),
        pydantic.Field(alias="set", description="Rotation speed in rounds per minute."),
    ] = None
    """
    Rotation speed in rounds per minute.
    """

    act: typing.Optional[float] = pydantic.Field(default=None)
    """
    Actual rotation speed in rounds per minute.
    """

    running: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Rotation ON/OFF status.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
