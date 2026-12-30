

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.campaign import Campaign
from ..types.campaign_results import CampaignResults
from ..types.campaign_status import CampaignStatus
from ..types.campaign_type import CampaignType
from ..types.metric import Metric
from ..types.shared_code_change import SharedCodeChange
from ..types.url_targeting import UrlTargeting
from .raw_client import AsyncRawCampaignsClient, RawCampaignsClient
from .types.create_campaign_request_action import CreateCampaignRequestAction
from .types.get_campaign_results_csv_request_browser import GetCampaignResultsCsvRequestBrowser
from .types.get_campaign_results_csv_request_device import GetCampaignResultsCsvRequestDevice
from .types.get_campaign_results_csv_request_source import GetCampaignResultsCsvRequestSource
from .types.get_campaign_results_request_browser import GetCampaignResultsRequestBrowser
from .types.get_campaign_results_request_device import GetCampaignResultsRequestDevice
from .types.get_campaign_results_request_source import GetCampaignResultsRequestSource
from .types.update_campaign_request_action import UpdateCampaignRequestAction


OMIT = typing.cast(typing.Any, ...)


class CampaignsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCampaignsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCampaignsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCampaignsClient
        """
        return self._raw_client

    def list_campaigns(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Campaign]:
        """
        Get a list of all the Campaigns in a Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you would like to list all Campaigns for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Campaign]
            Return all Campaigns

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.campaigns.list_campaigns(
            project_id=1,
        )
        """
        _response = self._raw_client.list_campaigns(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_campaign(
        self,
        *,
        project_id: int,
        action: typing.Optional[CreateCampaignRequestAction] = None,
        changes: typing.Optional[typing.Sequence[SharedCodeChange]] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        earliest: typing.Optional[dt.datetime] = OMIT,
        experiment_priorities: typing.Optional[typing.Sequence[typing.Sequence[int]]] = OMIT,
        holdback: typing.Optional[int] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        latest: typing.Optional[dt.datetime] = OMIT,
        metrics: typing.Optional[typing.Sequence[Metric]] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        status: typing.Optional[CampaignStatus] = OMIT,
        type: typing.Optional[CampaignType] = OMIT,
        url_targeting: typing.Optional[UrlTargeting] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Campaign:
        """
        Create a new Campaign in your account

        Parameters
        ----------
        project_id : int
            The Project ID the Campaign is in

        action : typing.Optional[CreateCampaignRequestAction]
            Action to change the state of the Campaign. 'publish' publishes your campaign, making any changes live to the world. Status will be 'paused'. 'start' publishes your campaign, making any changes live to the world. Status will be 'running'.

        changes : typing.Optional[typing.Sequence[SharedCodeChange]]
            A list of changes to apply to the Campaign.  This corresponds to the Campaign's Shared Code in the application.  Only supports 'custom_css' or 'custom_code' type changes.

        created : typing.Optional[dt.datetime]
            The time the Campaign was initially created

        description : typing.Optional[str]
            The description or goal for a Campaign

        earliest : typing.Optional[dt.datetime]
            The first time the Campaign was activated

        experiment_priorities : typing.Optional[typing.Sequence[typing.Sequence[int]]]
            A list of lists of Experiment IDs that indicate the relative priority of how to show those Experiments in the context of the Campaign. Each list inside of the list represents a group of Experiments of equal priority where groups that appear earlier in the list are of higher priority to be shown.

        holdback : typing.Optional[int]
            Percentage of visitors to exclude from personalization, measured in basis points. 100 basis points = 1% traffic. For example, a value of 500 would mean that 95% of visitors will see a personalized experience and 5% will see the holdback.

        id : typing.Optional[int]
            The unique identifier for the Campaign

        last_modified : typing.Optional[dt.datetime]
            The last time the Campaign was modified

        latest : typing.Optional[dt.datetime]
            The last time the Campaign was paused (not present if the Campaign still running)

        metrics : typing.Optional[typing.Sequence[Metric]]
            An ordered list of metrics to track for the Campaign

        name : typing.Optional[str]
            The name of the Campaign

        page_ids : typing.Optional[typing.Sequence[int]]
            A list of Page IDs used in the Campaign

        status : typing.Optional[CampaignStatus]
            Current state of the Campaign. not_started means the Campaign has never been published to the world. running means the Campaign is currently live to the world. paused means the Campaign has been published, but is currently not running. archived means the Campaign is paused and not visible in the web UI.

        type : typing.Optional[CampaignType]
            Indicates the type of this campaign. Campaigns created or fetched via the API should currently all have a type of `personalization`, but if you get a campaign_id for an experiment and look it up, you may get an `other` value.

        url_targeting : typing.Optional[UrlTargeting]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Campaign
            Return the created Campaign

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.campaigns.create_campaign(
            project_id=1000,
        )
        """
        _response = self._raw_client.create_campaign(
            project_id=project_id,
            action=action,
            changes=changes,
            created=created,
            description=description,
            earliest=earliest,
            experiment_priorities=experiment_priorities,
            holdback=holdback,
            id=id,
            last_modified=last_modified,
            latest=latest,
            metrics=metrics,
            name=name,
            page_ids=page_ids,
            status=status,
            type=type,
            url_targeting=url_targeting,
            request_options=request_options,
        )
        return _response.data

    def get_campaign(self, campaign_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Campaign:
        """
        Get metadata for a single Campaign

        Parameters
        ----------
        campaign_id : int
            The Campaign ID of the Campaign you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Campaign
            Return Campaign info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.campaigns.get_campaign(
            campaign_id=1,
        )
        """
        _response = self._raw_client.get_campaign(campaign_id, request_options=request_options)
        return _response.data

    def delete_campaign(self, campaign_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete Campaign by ID

        Parameters
        ----------
        campaign_id : int
            The Campaign ID of the Campaign you want to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.campaigns.delete_campaign(
            campaign_id=1,
        )
        """
        _response = self._raw_client.delete_campaign(campaign_id, request_options=request_options)
        return _response.data

    def update_campaign(
        self,
        campaign_id: int,
        *,
        action: typing.Optional[UpdateCampaignRequestAction] = None,
        changes: typing.Optional[typing.Sequence[SharedCodeChange]] = OMIT,
        description: typing.Optional[str] = OMIT,
        experiment_priorities: typing.Optional[typing.Sequence[typing.Sequence[int]]] = OMIT,
        holdback: typing.Optional[int] = OMIT,
        metrics: typing.Optional[typing.Sequence[Metric]] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        url_targeting: typing.Optional[UrlTargeting] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Campaign:
        """
        Update a Campaign

        Parameters
        ----------
        campaign_id : int
            The Campaign ID of the Campaign you want to change

        action : typing.Optional[UpdateCampaignRequestAction]
            Action to change the state of the Campaign. 'publish' publishes your campaign, making any changes live to the world without changing the status of the campaign. 'start' publishes your campaign, making any changes live to the world. Status will be 'running'. 'pause' stops the campaign. Status will be 'paused'. No new visitors will see the campaign until it is resumed. 'resume' resumes the campaign from a paused status without publishing any new changes. Status will be 'running'. 'unarchive' unarchives an archived campaign. Status will be 'paused'.

        changes : typing.Optional[typing.Sequence[SharedCodeChange]]
            A list of changes to apply to the Campaign

        description : typing.Optional[str]
            The description or goal for a Campaign

        experiment_priorities : typing.Optional[typing.Sequence[typing.Sequence[int]]]
            A list of lists of Experiment IDs that indicate the relative priority of how to show those Experiments in the context of the Campaign. Each list inside of the list represents a group of Experiments of equal priority where groups that appear earlier in the list are of higher priority to be shown.

        holdback : typing.Optional[int]
            Percentage of visitors to exclude from personalization, measured in basis points. 100 basis points = 1% traffic. For example, a value of 500 would mean that 95% of visitors will see a personalized experience and 5% will see the holdback.

        metrics : typing.Optional[typing.Sequence[Metric]]
            An ordered list of metrics to track for the Campaign

        name : typing.Optional[str]
            The name of the Campaign

        page_ids : typing.Optional[typing.Sequence[int]]
            A list of Page IDs used in the Campaign.  Only `url_targeting` or `page_ids` can be used when updating a Campaign, but not both.

        url_targeting : typing.Optional[UrlTargeting]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Campaign
            Return the updated Campaign

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.campaigns.update_campaign(
            campaign_id=1,
        )
        """
        _response = self._raw_client.update_campaign(
            campaign_id,
            action=action,
            changes=changes,
            description=description,
            experiment_priorities=experiment_priorities,
            holdback=holdback,
            metrics=metrics,
            name=name,
            page_ids=page_ids,
            url_targeting=url_targeting,
            request_options=request_options,
        )
        return _response.data

    def get_campaign_results(
        self,
        campaign_id: int,
        *,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        browser: typing.Optional[GetCampaignResultsRequestBrowser] = None,
        device: typing.Optional[GetCampaignResultsRequestDevice] = None,
        source: typing.Optional[GetCampaignResultsRequestSource] = None,
        attribute_id: typing.Optional[int] = None,
        attribute_value: typing.Optional[str] = None,
        segment_conditions: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[CampaignResults]:
        """
        Get results for a Campaign

        Parameters
        ----------
        campaign_id : int
            The ID for the Campaign you want results for

        start_time : typing.Optional[dt.datetime]
            The start time of the time interval (beginning time included) used to calculate the results over. If unspecified, defaults to the time that the Campaign was first activated. The start time will be rounded the smallest time modulo 5 minutes larger or equal to start_time.

        end_time : typing.Optional[dt.datetime]
            The end of the time interval (end time excluded) used to calculate results over. If unspecified, defaults to the current time if the Experiment is still running, otherwise defaults to the time the experiment was last active. The end time will be rounded to the largest time modulo 5 minutes smaller or equal to end_time. The end_time in the response may be earlier than requested if fresher results are not available yet. In this case, the results will continue to calculate in the background and subsequent requests will eventually return the full results.

        browser : typing.Optional[GetCampaignResultsRequestBrowser]
            Browser to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [device, source, attribute_id, attribute_value].

        device : typing.Optional[GetCampaignResultsRequestDevice]
            Device to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, source, attribute_id, attribute_value].

        source : typing.Optional[GetCampaignResultsRequestSource]
            Source to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, device, attribute_id, attribute_value].
            Campaign: Contains users that arrive on a URL containing a 'utm_campaign,' 'utm_source,' 'gclid,' or 'otm_source' query parameter. If the URL contains one of these parameters, the visitor will count as "Campaign" traffic even if they arrived through search.
            Direct:  Includes all users who do not have any external referrer in their URL.
            Referral: Includes all users that come from another URL that doesn't count as Campaign.

        attribute_id : typing.Optional[int]
            ID of the attribute to segment results by. Requests containing attribute_id will return the results for all visitors that have attribute_value for the attribute represented by attribute_id. If present, the attribute_value parameter must also be present, and it cannot be sent with any other segmentation parameters, i.e. any parameters in [browser, device, source].

        attribute_value : typing.Optional[str]
            UTF-8 encoded value correlating to attribute_id. If present, the attribute_id parameter must also be present. This parameter also requires attribute_id to be set, and cannot be sent with any other segmentation parameters, i.e. any parameters in [browser, device, source].

        segment_conditions : typing.Optional[str]
            (BETA) A string representation of a JSON Segment Conditions Expression. This parameter can be either URL-escaped stringified JSON or Base64-encoded stringified JSON using URL-safe alphabet (preferred).
            Segment Conditions Expressions consist of Logical Expressions and Match Expressions.
            Logical Expressions are represented as an array of the format [<operator>, <expression>...], where the supported operators are "and", "or" and "not".
            Match Expressions are represented as an object of the format {"attribute_id": <attribute_id>, "attribute_value": <value>[, "match_type": <match_type>]}, where supported values for match_type are "exact" match type will match only an exact string match between "value" string and the attribute value. "substring" match type will match if "value" is a substring of the attribute value. "prefix" match type will match if "value" is a string prefix of the attribute value. "regex" match type will match if "value" is a regular expression match for the attribute value. The default match_type is "exact".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[CampaignResults]
            Return Campaign results

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.campaigns.get_campaign_results(
            campaign_id=1,
        )
        """
        _response = self._raw_client.get_campaign_results(
            campaign_id,
            start_time=start_time,
            end_time=end_time,
            browser=browser,
            device=device,
            source=source,
            attribute_id=attribute_id,
            attribute_value=attribute_value,
            segment_conditions=segment_conditions,
            request_options=request_options,
        )
        return _response.data

    def get_campaign_results_csv(
        self,
        campaign_id: int,
        *,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        browser: typing.Optional[GetCampaignResultsCsvRequestBrowser] = None,
        device: typing.Optional[GetCampaignResultsCsvRequestDevice] = None,
        source: typing.Optional[GetCampaignResultsCsvRequestSource] = None,
        attribute_id: typing.Optional[int] = None,
        attribute_value: typing.Optional[str] = None,
        segment_conditions: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        (BETA) Get results for a Campaign as a CSV

        Parameters
        ----------
        campaign_id : int
            The ID for the Campaign you want results for

        start_time : typing.Optional[dt.datetime]
            The start time of the time interval (beginning time included) used to calculate the results over. If unspecified, defaults to the time that the Campaign was first activated. The start time will be rounded the smallest time modulo 5 minutes larger or equal to start_time.

        end_time : typing.Optional[dt.datetime]
            The end of the time interval (end time excluded) used to calculate results over. If unspecified, defaults to the current time if the Experiment is still running, otherwise defaults to the time the experiment was last active. The end time will be rounded to the largest time modulo 5 minutes smaller or equal to end_time. The end_time in the response may be earlier than requested if fresher results are not available yet. In this case, the results will continue to calculate in the background and subsequent requests will eventually return the full results.

        browser : typing.Optional[GetCampaignResultsCsvRequestBrowser]
            Browser to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [device, source, attribute_id, attribute_value].

        device : typing.Optional[GetCampaignResultsCsvRequestDevice]
            Device to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, source, attribute_id, attribute_value].

        source : typing.Optional[GetCampaignResultsCsvRequestSource]
            Source to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, device, attribute_id, attribute_value].
            Campaign: Contains users that arrive on a URL containing a 'utm_campaign,' 'utm_source,' 'gclid,' or 'otm_source' query parameter. If the URL contains one of these parameters, the visitor will count as "Campaign" traffic even if they arrived through search.
            Direct:  Includes all users who do not have any external referrer in their URL.
            Referral: Includes all users that come from another URL that doesn't count as Campaign.

        attribute_id : typing.Optional[int]
            ID of the attribute to segment results by. Requests containing attribute_id will return the results for all visitors that have attribute_value for the attribute represented by attribute_id. If present, the attribute_value parameter must also be present, and it cannot be sent with any other segmentation parameters, i.e. any parameters in [browser, device, source].

        attribute_value : typing.Optional[str]
            UTF-8 encoded value correlating to attribute_id. If present, the attribute_id parameter must also be present. This parameter also requires attribute_id to be set, and cannot be sent with any other segmentation parameters, i.e. any parameters in [browser, device, source].

        segment_conditions : typing.Optional[str]
            (BETA) A string representation of a JSON Segment Conditions Expression. This parameter can be either URL-escaped stringified JSON or Base64-encoded stringified JSON using URL-safe alphabet (preferred).
            Segment Conditions Expressions consist of Logical Expressions and Match Expressions.
            Logical Expressions are represented as an array of the format [<operator>, <expression>...], where the supported operators are "and", "or" and "not".
            Match Expressions are represented as an object of the format {"attribute_id": <attribute_id>, "attribute_value": <value>[, "match_type": <match_type>]}, where supported values for match_type are "exact" match type will match only an exact string match between "value" string and the attribute value. "substring" match type will match if "value" is a substring of the attribute value. "prefix" match type will match if "value" is a string prefix of the attribute value. "regex" match type will match if "value" is a regular expression match for the attribute value. The default match_type is "exact".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.campaigns.get_campaign_results_csv(
            campaign_id=1,
        )
        """
        _response = self._raw_client.get_campaign_results_csv(
            campaign_id,
            start_time=start_time,
            end_time=end_time,
            browser=browser,
            device=device,
            source=source,
            attribute_id=attribute_id,
            attribute_value=attribute_value,
            segment_conditions=segment_conditions,
            request_options=request_options,
        )
        return _response.data


class AsyncCampaignsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCampaignsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCampaignsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCampaignsClient
        """
        return self._raw_client

    async def list_campaigns(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Campaign]:
        """
        Get a list of all the Campaigns in a Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you would like to list all Campaigns for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Campaign]
            Return all Campaigns

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.campaigns.list_campaigns(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_campaigns(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_campaign(
        self,
        *,
        project_id: int,
        action: typing.Optional[CreateCampaignRequestAction] = None,
        changes: typing.Optional[typing.Sequence[SharedCodeChange]] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        earliest: typing.Optional[dt.datetime] = OMIT,
        experiment_priorities: typing.Optional[typing.Sequence[typing.Sequence[int]]] = OMIT,
        holdback: typing.Optional[int] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        latest: typing.Optional[dt.datetime] = OMIT,
        metrics: typing.Optional[typing.Sequence[Metric]] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        status: typing.Optional[CampaignStatus] = OMIT,
        type: typing.Optional[CampaignType] = OMIT,
        url_targeting: typing.Optional[UrlTargeting] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Campaign:
        """
        Create a new Campaign in your account

        Parameters
        ----------
        project_id : int
            The Project ID the Campaign is in

        action : typing.Optional[CreateCampaignRequestAction]
            Action to change the state of the Campaign. 'publish' publishes your campaign, making any changes live to the world. Status will be 'paused'. 'start' publishes your campaign, making any changes live to the world. Status will be 'running'.

        changes : typing.Optional[typing.Sequence[SharedCodeChange]]
            A list of changes to apply to the Campaign.  This corresponds to the Campaign's Shared Code in the application.  Only supports 'custom_css' or 'custom_code' type changes.

        created : typing.Optional[dt.datetime]
            The time the Campaign was initially created

        description : typing.Optional[str]
            The description or goal for a Campaign

        earliest : typing.Optional[dt.datetime]
            The first time the Campaign was activated

        experiment_priorities : typing.Optional[typing.Sequence[typing.Sequence[int]]]
            A list of lists of Experiment IDs that indicate the relative priority of how to show those Experiments in the context of the Campaign. Each list inside of the list represents a group of Experiments of equal priority where groups that appear earlier in the list are of higher priority to be shown.

        holdback : typing.Optional[int]
            Percentage of visitors to exclude from personalization, measured in basis points. 100 basis points = 1% traffic. For example, a value of 500 would mean that 95% of visitors will see a personalized experience and 5% will see the holdback.

        id : typing.Optional[int]
            The unique identifier for the Campaign

        last_modified : typing.Optional[dt.datetime]
            The last time the Campaign was modified

        latest : typing.Optional[dt.datetime]
            The last time the Campaign was paused (not present if the Campaign still running)

        metrics : typing.Optional[typing.Sequence[Metric]]
            An ordered list of metrics to track for the Campaign

        name : typing.Optional[str]
            The name of the Campaign

        page_ids : typing.Optional[typing.Sequence[int]]
            A list of Page IDs used in the Campaign

        status : typing.Optional[CampaignStatus]
            Current state of the Campaign. not_started means the Campaign has never been published to the world. running means the Campaign is currently live to the world. paused means the Campaign has been published, but is currently not running. archived means the Campaign is paused and not visible in the web UI.

        type : typing.Optional[CampaignType]
            Indicates the type of this campaign. Campaigns created or fetched via the API should currently all have a type of `personalization`, but if you get a campaign_id for an experiment and look it up, you may get an `other` value.

        url_targeting : typing.Optional[UrlTargeting]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Campaign
            Return the created Campaign

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.campaigns.create_campaign(
                project_id=1000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_campaign(
            project_id=project_id,
            action=action,
            changes=changes,
            created=created,
            description=description,
            earliest=earliest,
            experiment_priorities=experiment_priorities,
            holdback=holdback,
            id=id,
            last_modified=last_modified,
            latest=latest,
            metrics=metrics,
            name=name,
            page_ids=page_ids,
            status=status,
            type=type,
            url_targeting=url_targeting,
            request_options=request_options,
        )
        return _response.data

    async def get_campaign(
        self, campaign_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Campaign:
        """
        Get metadata for a single Campaign

        Parameters
        ----------
        campaign_id : int
            The Campaign ID of the Campaign you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Campaign
            Return Campaign info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.campaigns.get_campaign(
                campaign_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_campaign(campaign_id, request_options=request_options)
        return _response.data

    async def delete_campaign(
        self, campaign_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete Campaign by ID

        Parameters
        ----------
        campaign_id : int
            The Campaign ID of the Campaign you want to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.campaigns.delete_campaign(
                campaign_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_campaign(campaign_id, request_options=request_options)
        return _response.data

    async def update_campaign(
        self,
        campaign_id: int,
        *,
        action: typing.Optional[UpdateCampaignRequestAction] = None,
        changes: typing.Optional[typing.Sequence[SharedCodeChange]] = OMIT,
        description: typing.Optional[str] = OMIT,
        experiment_priorities: typing.Optional[typing.Sequence[typing.Sequence[int]]] = OMIT,
        holdback: typing.Optional[int] = OMIT,
        metrics: typing.Optional[typing.Sequence[Metric]] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        url_targeting: typing.Optional[UrlTargeting] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Campaign:
        """
        Update a Campaign

        Parameters
        ----------
        campaign_id : int
            The Campaign ID of the Campaign you want to change

        action : typing.Optional[UpdateCampaignRequestAction]
            Action to change the state of the Campaign. 'publish' publishes your campaign, making any changes live to the world without changing the status of the campaign. 'start' publishes your campaign, making any changes live to the world. Status will be 'running'. 'pause' stops the campaign. Status will be 'paused'. No new visitors will see the campaign until it is resumed. 'resume' resumes the campaign from a paused status without publishing any new changes. Status will be 'running'. 'unarchive' unarchives an archived campaign. Status will be 'paused'.

        changes : typing.Optional[typing.Sequence[SharedCodeChange]]
            A list of changes to apply to the Campaign

        description : typing.Optional[str]
            The description or goal for a Campaign

        experiment_priorities : typing.Optional[typing.Sequence[typing.Sequence[int]]]
            A list of lists of Experiment IDs that indicate the relative priority of how to show those Experiments in the context of the Campaign. Each list inside of the list represents a group of Experiments of equal priority where groups that appear earlier in the list are of higher priority to be shown.

        holdback : typing.Optional[int]
            Percentage of visitors to exclude from personalization, measured in basis points. 100 basis points = 1% traffic. For example, a value of 500 would mean that 95% of visitors will see a personalized experience and 5% will see the holdback.

        metrics : typing.Optional[typing.Sequence[Metric]]
            An ordered list of metrics to track for the Campaign

        name : typing.Optional[str]
            The name of the Campaign

        page_ids : typing.Optional[typing.Sequence[int]]
            A list of Page IDs used in the Campaign.  Only `url_targeting` or `page_ids` can be used when updating a Campaign, but not both.

        url_targeting : typing.Optional[UrlTargeting]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Campaign
            Return the updated Campaign

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.campaigns.update_campaign(
                campaign_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_campaign(
            campaign_id,
            action=action,
            changes=changes,
            description=description,
            experiment_priorities=experiment_priorities,
            holdback=holdback,
            metrics=metrics,
            name=name,
            page_ids=page_ids,
            url_targeting=url_targeting,
            request_options=request_options,
        )
        return _response.data

    async def get_campaign_results(
        self,
        campaign_id: int,
        *,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        browser: typing.Optional[GetCampaignResultsRequestBrowser] = None,
        device: typing.Optional[GetCampaignResultsRequestDevice] = None,
        source: typing.Optional[GetCampaignResultsRequestSource] = None,
        attribute_id: typing.Optional[int] = None,
        attribute_value: typing.Optional[str] = None,
        segment_conditions: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[CampaignResults]:
        """
        Get results for a Campaign

        Parameters
        ----------
        campaign_id : int
            The ID for the Campaign you want results for

        start_time : typing.Optional[dt.datetime]
            The start time of the time interval (beginning time included) used to calculate the results over. If unspecified, defaults to the time that the Campaign was first activated. The start time will be rounded the smallest time modulo 5 minutes larger or equal to start_time.

        end_time : typing.Optional[dt.datetime]
            The end of the time interval (end time excluded) used to calculate results over. If unspecified, defaults to the current time if the Experiment is still running, otherwise defaults to the time the experiment was last active. The end time will be rounded to the largest time modulo 5 minutes smaller or equal to end_time. The end_time in the response may be earlier than requested if fresher results are not available yet. In this case, the results will continue to calculate in the background and subsequent requests will eventually return the full results.

        browser : typing.Optional[GetCampaignResultsRequestBrowser]
            Browser to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [device, source, attribute_id, attribute_value].

        device : typing.Optional[GetCampaignResultsRequestDevice]
            Device to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, source, attribute_id, attribute_value].

        source : typing.Optional[GetCampaignResultsRequestSource]
            Source to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, device, attribute_id, attribute_value].
            Campaign: Contains users that arrive on a URL containing a 'utm_campaign,' 'utm_source,' 'gclid,' or 'otm_source' query parameter. If the URL contains one of these parameters, the visitor will count as "Campaign" traffic even if they arrived through search.
            Direct:  Includes all users who do not have any external referrer in their URL.
            Referral: Includes all users that come from another URL that doesn't count as Campaign.

        attribute_id : typing.Optional[int]
            ID of the attribute to segment results by. Requests containing attribute_id will return the results for all visitors that have attribute_value for the attribute represented by attribute_id. If present, the attribute_value parameter must also be present, and it cannot be sent with any other segmentation parameters, i.e. any parameters in [browser, device, source].

        attribute_value : typing.Optional[str]
            UTF-8 encoded value correlating to attribute_id. If present, the attribute_id parameter must also be present. This parameter also requires attribute_id to be set, and cannot be sent with any other segmentation parameters, i.e. any parameters in [browser, device, source].

        segment_conditions : typing.Optional[str]
            (BETA) A string representation of a JSON Segment Conditions Expression. This parameter can be either URL-escaped stringified JSON or Base64-encoded stringified JSON using URL-safe alphabet (preferred).
            Segment Conditions Expressions consist of Logical Expressions and Match Expressions.
            Logical Expressions are represented as an array of the format [<operator>, <expression>...], where the supported operators are "and", "or" and "not".
            Match Expressions are represented as an object of the format {"attribute_id": <attribute_id>, "attribute_value": <value>[, "match_type": <match_type>]}, where supported values for match_type are "exact" match type will match only an exact string match between "value" string and the attribute value. "substring" match type will match if "value" is a substring of the attribute value. "prefix" match type will match if "value" is a string prefix of the attribute value. "regex" match type will match if "value" is a regular expression match for the attribute value. The default match_type is "exact".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[CampaignResults]
            Return Campaign results

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.campaigns.get_campaign_results(
                campaign_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_campaign_results(
            campaign_id,
            start_time=start_time,
            end_time=end_time,
            browser=browser,
            device=device,
            source=source,
            attribute_id=attribute_id,
            attribute_value=attribute_value,
            segment_conditions=segment_conditions,
            request_options=request_options,
        )
        return _response.data

    async def get_campaign_results_csv(
        self,
        campaign_id: int,
        *,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        browser: typing.Optional[GetCampaignResultsCsvRequestBrowser] = None,
        device: typing.Optional[GetCampaignResultsCsvRequestDevice] = None,
        source: typing.Optional[GetCampaignResultsCsvRequestSource] = None,
        attribute_id: typing.Optional[int] = None,
        attribute_value: typing.Optional[str] = None,
        segment_conditions: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        (BETA) Get results for a Campaign as a CSV

        Parameters
        ----------
        campaign_id : int
            The ID for the Campaign you want results for

        start_time : typing.Optional[dt.datetime]
            The start time of the time interval (beginning time included) used to calculate the results over. If unspecified, defaults to the time that the Campaign was first activated. The start time will be rounded the smallest time modulo 5 minutes larger or equal to start_time.

        end_time : typing.Optional[dt.datetime]
            The end of the time interval (end time excluded) used to calculate results over. If unspecified, defaults to the current time if the Experiment is still running, otherwise defaults to the time the experiment was last active. The end time will be rounded to the largest time modulo 5 minutes smaller or equal to end_time. The end_time in the response may be earlier than requested if fresher results are not available yet. In this case, the results will continue to calculate in the background and subsequent requests will eventually return the full results.

        browser : typing.Optional[GetCampaignResultsCsvRequestBrowser]
            Browser to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [device, source, attribute_id, attribute_value].

        device : typing.Optional[GetCampaignResultsCsvRequestDevice]
            Device to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, source, attribute_id, attribute_value].

        source : typing.Optional[GetCampaignResultsCsvRequestSource]
            Source to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, device, attribute_id, attribute_value].
            Campaign: Contains users that arrive on a URL containing a 'utm_campaign,' 'utm_source,' 'gclid,' or 'otm_source' query parameter. If the URL contains one of these parameters, the visitor will count as "Campaign" traffic even if they arrived through search.
            Direct:  Includes all users who do not have any external referrer in their URL.
            Referral: Includes all users that come from another URL that doesn't count as Campaign.

        attribute_id : typing.Optional[int]
            ID of the attribute to segment results by. Requests containing attribute_id will return the results for all visitors that have attribute_value for the attribute represented by attribute_id. If present, the attribute_value parameter must also be present, and it cannot be sent with any other segmentation parameters, i.e. any parameters in [browser, device, source].

        attribute_value : typing.Optional[str]
            UTF-8 encoded value correlating to attribute_id. If present, the attribute_id parameter must also be present. This parameter also requires attribute_id to be set, and cannot be sent with any other segmentation parameters, i.e. any parameters in [browser, device, source].

        segment_conditions : typing.Optional[str]
            (BETA) A string representation of a JSON Segment Conditions Expression. This parameter can be either URL-escaped stringified JSON or Base64-encoded stringified JSON using URL-safe alphabet (preferred).
            Segment Conditions Expressions consist of Logical Expressions and Match Expressions.
            Logical Expressions are represented as an array of the format [<operator>, <expression>...], where the supported operators are "and", "or" and "not".
            Match Expressions are represented as an object of the format {"attribute_id": <attribute_id>, "attribute_value": <value>[, "match_type": <match_type>]}, where supported values for match_type are "exact" match type will match only an exact string match between "value" string and the attribute value. "substring" match type will match if "value" is a substring of the attribute value. "prefix" match type will match if "value" is a string prefix of the attribute value. "regex" match type will match if "value" is a regular expression match for the attribute value. The default match_type is "exact".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.campaigns.get_campaign_results_csv(
                campaign_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_campaign_results_csv(
            campaign_id,
            start_time=start_time,
            end_time=end_time,
            browser=browser,
            device=device,
            source=source,
            attribute_id=attribute_id,
            attribute_value=attribute_value,
            segment_conditions=segment_conditions,
            request_options=request_options,
        )
        return _response.data
