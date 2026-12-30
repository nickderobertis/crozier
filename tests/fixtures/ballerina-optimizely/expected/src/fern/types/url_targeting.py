

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .url_targeting_activation_type import UrlTargetingActivationType


class UrlTargeting(UniversalBaseModel):
    activation_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Stringified Javascript function that determines when the Page is activated. Only required when activation_type is 'polling' or 'callback'.
    """

    activation_type: typing.Optional[UrlTargetingActivationType] = pydantic.Field(default=None)
    """
    How this page is activated.  See the full documentation on the Page object.
    """

    conditions: typing.Optional[str] = pydantic.Field(default=None)
    """
    Conditions to activate the experiment; our knowledge base article on Activation Types is the best guide for how to set up this data.
    """

    edit_url: str = pydantic.Field()
    """
    URL to load in the editor for this page
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique string identifier for this Page within the Project
    """

    page_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier of the Page that represents the experiment or campaign's URL Targeting.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
