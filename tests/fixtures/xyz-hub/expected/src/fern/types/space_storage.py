

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .space_storage_params import SpaceStorageParams


class SpaceStorage(UniversalBaseModel):
    """
    The configuration of the space storage provider to be contacted by the space API.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the connector to contact.
    """

    params: typing.Optional[SpaceStorageParams] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
