

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NlpMeaningMeaningRemodeling(UniversalBaseModel):
    deletion: typing.Optional[bool] = pydantic.Field(default=None)
    """
    This field can be set to true to indicate that the associated part of the schema is being deleted as part of the remodeling.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The remodeling ID. Each remodeling has a unique ID that is used to associate changes with that remodeling.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
