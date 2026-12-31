

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_object import ServiceObject
from .version_object import VersionObject


class ApiObject(UniversalBaseModel):
    """
    API version and supported services
    """

    services: typing.Optional[typing.List[ServiceObject]] = pydantic.Field(default=None)
    """
    An array which holds service objects
    """

    version: typing.Optional[VersionObject] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
