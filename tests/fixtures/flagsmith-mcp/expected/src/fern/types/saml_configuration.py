

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SamlConfiguration(UniversalBaseModel):
    id: typing.Optional[int] = None
    organisation: int
    name: str = pydantic.Field()
    """
    An alphanumeric string to uniquely identify the saml configuration.
    """

    frontend_url: str = pydantic.Field()
    """
    Base URL to redirect to on a successful SAML authentication, e.g. https://app.flagsmith.com/
    """

    idp_metadata_xml: typing.Optional[str] = None
    allow_idp_initiated: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
