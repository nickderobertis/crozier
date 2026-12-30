

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .o_auth_application import OAuthApplication


class OAuthApplications(UniversalBaseModel):
    data: typing.List[OAuthApplication]
    total_count: int = pydantic.Field()
    """
    Total number of OAuth applications
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
