

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LiveServerGoAway(UniversalBaseModel):
    """
    Server will not be able to service client soon.
    """

    time_left: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeLeft"),
        pydantic.Field(
            alias="timeLeft",
            description="The remaining time before the connection will be terminated as ABORTED. The minimal time returned here is specified differently together with the rate limits for a given model.",
        ),
    ] = None
    """
    The remaining time before the connection will be terminated as ABORTED. The minimal time returned here is specified differently together with the rate limits for a given model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
