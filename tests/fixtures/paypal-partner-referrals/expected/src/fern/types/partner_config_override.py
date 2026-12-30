

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PartnerConfigOverride(UniversalBaseModel):
    """
    The preference to customize the web experience of the customer by overriding that is set at the Partner's Account.
    """

    return_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL to which to redirect the customer upon completion of the onboarding process.
    """

    return_url_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of the return URL.
    """

    show_add_credit_card: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether to show an add credit card page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
