

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.posture_integration import PostureIntegration


class GetPostureIntegrationsResponse(UniversalBaseModel):
    integrations: typing.Optional[typing.List[PostureIntegration]] = pydantic.Field(default=None)
    """
    List of PostureIntegrations.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
