

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .pastes_limit import PastesLimit


class LimitsResponse(UniversalBaseModel):
    pastes_limit: typing_extensions.Annotated[
        PastesLimit,
        FieldMetadata(alias="pastesLimit"),
        pydantic.Field(alias="pastesLimit", description="The number of pastes the user can create via the public API"),
    ]
    """
    The number of pastes the user can create via the public API
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
