

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Metadata(UniversalBaseModel):
    """
    Represents metadata about other entities.
    """

    version: typing.Optional[int] = None
    created_by: typing.Optional[str] = None
    created_on: typing.Optional[dt.datetime] = None
    last_modified_by: typing.Optional[str] = None
    last_modified_on: typing.Optional[dt.datetime] = None
    pdm_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The version of the PDM used to generate the entity
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
