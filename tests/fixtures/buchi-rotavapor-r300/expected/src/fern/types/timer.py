

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .program import Program


class Timer(Program):
    """
    Timer mode parameters.
    """

    set_: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="set"),
        pydantic.Field(
            alias="set",
            description="Set time value in seconds. Needs to be a multiple of 60 seconds. If it isn't it's rounded down accordingly.",
        ),
    ]
    """
    Set time value in seconds. Needs to be a multiple of 60 seconds. If it isn't it's rounded down accordingly.
    """

    remaining: typing.Optional[int] = pydantic.Field(default=None)
    """
    Remaining time in seconds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
