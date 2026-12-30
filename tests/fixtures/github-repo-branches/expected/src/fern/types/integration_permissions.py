

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IntegrationPermissions(UniversalBaseModel):
    """
    The set of permissions for the GitHub app
    """

    issues: typing.Optional[str] = None
    checks: typing.Optional[str] = None
    metadata: typing.Optional[str] = None
    contents: typing.Optional[str] = None
    deployments: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
