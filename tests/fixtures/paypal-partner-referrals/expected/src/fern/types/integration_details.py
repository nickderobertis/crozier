

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .classic_api_integration import ClassicApiIntegration
from .rest_api_integration import RestApiIntegration


class IntegrationDetails(UniversalBaseModel):
    """
    The integration details for the partner and customer relationship. Required if `operation` is `API_INTEGRATION`.
    """

    classic_api_integration: typing.Optional[ClassicApiIntegration] = None
    rest_api_integration: typing.Optional[RestApiIntegration] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
