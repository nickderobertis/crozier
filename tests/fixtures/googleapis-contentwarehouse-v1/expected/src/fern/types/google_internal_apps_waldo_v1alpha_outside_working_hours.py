

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleInternalAppsWaldoV1AlphaOutsideWorkingHours(UniversalBaseModel):
    """
    The status indicating the user doesn't work at this time.
    """

    come_back_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="comeBackTime"),
        pydantic.Field(
            alias="comeBackTime",
            description="The closest time when the user will be available after this block. This might be different from the start of the working hours in Calendar, because the given OutsideWorkingHours interval might be followed by OOO.",
        ),
    ] = None
    """
    The closest time when the user will be available after this block. This might be different from the start of the working hours in Calendar, because the given OutsideWorkingHours interval might be followed by OOO.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
