

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .principal_model import PrincipalModel


class HoneybeeAwsResourceTemplatePrincipalModel(PrincipalModel):
    repository_name: str = pydantic.Field()
    """
    The name of the repository for the template. This is specified in the configuration key
    `cache_resource_templates.repositories[n].name`
    """

    resource_identifier: str
    resource_url: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
