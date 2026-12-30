

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .page_activation_type import PageActivationType
from .page_category import PageCategory
from .page_page_type import PagePageType


class Page(UniversalBaseModel):
    activation_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Stringified Javascript function that determines when the Page is activated. Only required when activation_type is 'polling' or 'callback'.
    """

    activation_type: typing.Optional[PageActivationType] = pydantic.Field(default=None)
    """
    Page activation type is a trigger that determines when the page is activated. Triggers tell Optimizely when to start checking whether certain conditions are true
    'Immediate' activation mode activates the page as soon as the snippet loads.
    'Polling' activation mode polls every 50ms until 'activation_code' evaluates to True, then activates the page.
    'Callback' activation mode activates the page when the event defined by 'activation_code' is triggered.
    'Manual' activation mode requires code within the subject app to explicitly trigger page activation.
    'DOM Changed' sets the page to trigger when the DOM changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
    'URL Changed' sets the page to trigger when the URL changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
    """

    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the Page has been archived
    """

    category: typing.Optional[PageCategory] = pydantic.Field(default=None)
    """
    The category this Page is grouped under
    """

    conditions: typing.Optional[str] = pydantic.Field(default=None)
    """
    Stringified array of the conditions that activate the Page. The array contains Page Condition JSON dicts joined by "and" and "or".
    Each individual Page Condition dict has format {"type": "url", "match_type": <match_type>, "value": <value>} where match_types are:
    "simple" match type will match if "value" matches the hostname and path of the Page URL.
    "exact" match type will match only an exact string match between "value" and the Page URL.
    "substring" match type will match if "value" is a substring of the Page URL.
    "regex" match type will match if "value" is a regular expression match for the Page URL.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Date created
    """

    edit_url: str = pydantic.Field()
    """
    URL of the Page
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier of the Page
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique string identifier for this Page within the Project
    """

    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Date last modified
    """

    name: str = pydantic.Field()
    """
    Name of the Page
    """

    page_type: typing.Optional[PagePageType] = pydantic.Field(default=None)
    """
    Type of Page
    """

    project_id: int = pydantic.Field()
    """
    ID of the Page's Project
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
