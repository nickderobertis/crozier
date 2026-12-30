

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AppsPeopleOzExternalMergedpeopleapiOrganizationProject(UniversalBaseModel):
    description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    role: typing.Optional[str] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mapped from StandardProjectTag / CustomProjectTag
    """

    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
