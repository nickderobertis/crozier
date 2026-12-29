

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PostOpenFormsFormIntegrationsRequestData(UniversalBaseModel):
    webhook_url: str = pydantic.Field()
    """
    The URL where submissions will be sent
    """

    provider_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional Make scenario URL stored with a Make integration
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
