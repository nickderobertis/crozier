

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PublicationLimits(UniversalBaseModel):
    """
    Requested ceilings. Omitted fields resolve to provider defaults; requests above provider maxima are rejected.
    """

    max_input_bytes: typing.Optional[int] = None
    max_runtime_ms: typing.Optional[int] = None
    max_memory_bytes: typing.Optional[int] = None
    max_output_bytes: typing.Optional[int] = None
    fuel_limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Zero means no separate fuel ceiling within the runtime limit.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
