

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GroundingChunkStringList(UniversalBaseModel):
    """
    A list of string values. This data type is not supported in Vertex AI.
    """

    values: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The string values of the list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
