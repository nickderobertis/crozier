

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .campaign_status import CampaignStatus
from .campaign_type import CampaignType
from .metric import Metric
from .shared_code_change import SharedCodeChange
from .url_targeting import UrlTargeting


class Campaign(UniversalBaseModel):
    changes: typing.Optional[typing.List[SharedCodeChange]] = pydantic.Field(default=None)
    """
    A list of changes to apply to the Campaign.  This corresponds to the Campaign's Shared Code in the application.  Only supports 'custom_css' or 'custom_code' type changes.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time the Campaign was initially created
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description or goal for a Campaign
    """

    earliest: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The first time the Campaign was activated
    """

    experiment_priorities: typing.Optional[typing.List[typing.List[int]]] = pydantic.Field(default=None)
    """
    A list of lists of Experiment IDs that indicate the relative priority of how to show those Experiments in the context of the Campaign. Each list inside of the list represents a group of Experiments of equal priority where groups that appear earlier in the list are of higher priority to be shown.
    """

    holdback: typing.Optional[int] = pydantic.Field(default=None)
    """
    Percentage of visitors to exclude from personalization, measured in basis points. 100 basis points = 1% traffic. For example, a value of 500 would mean that 95% of visitors will see a personalized experience and 5% will see the holdback.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the Campaign
    """

    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time the Campaign was modified
    """

    latest: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time the Campaign was paused (not present if the Campaign still running)
    """

    metrics: typing.Optional[typing.List[Metric]] = pydantic.Field(default=None)
    """
    An ordered list of metrics to track for the Campaign
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Campaign
    """

    page_ids: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    A list of Page IDs used in the Campaign
    """

    project_id: int = pydantic.Field()
    """
    The Project ID the Campaign is in
    """

    status: typing.Optional[CampaignStatus] = pydantic.Field(default=None)
    """
    Current state of the Campaign. not_started means the Campaign has never been published to the world. running means the Campaign is currently live to the world. paused means the Campaign has been published, but is currently not running. archived means the Campaign is paused and not visible in the web UI.
    """

    type: typing.Optional[CampaignType] = pydantic.Field(default=None)
    """
    Indicates the type of this campaign. Campaigns created or fetched via the API should currently all have a type of `personalization`, but if you get a campaign_id for an experiment and look it up, you may get an `other` value.
    """

    url_targeting: typing.Optional[UrlTargeting] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
