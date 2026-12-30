

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .compatible_application import CompatibleApplication


class CompatibleApplicationsResponse(UniversalBaseModel):
    compatible_applications: typing.List[CompatibleApplication] = pydantic.Field()
    """
    Applications compatible with the initiating application.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
