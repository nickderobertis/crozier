

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PastesLimit(UniversalBaseModel):
    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of pastes the user can create via the public API in the current window
    """

    used: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of pastes the user has already created via the public API in the current window
    """

    resets_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="resetsAt"),
        pydantic.Field(
            alias="resetsAt",
            description="The time when the current window resets and the int PastesLimit.Used count goes back to 0",
        ),
    ] = None
    """
    The time when the current window resets and the int PastesLimit.Used count goes back to 0
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
