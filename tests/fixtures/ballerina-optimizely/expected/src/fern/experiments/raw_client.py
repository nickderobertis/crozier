

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.gone_error import GoneError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.experiment import Experiment
from ..types.experiment_environment import ExperimentEnvironment
from ..types.experiment_environment_update import ExperimentEnvironmentUpdate
from ..types.experiment_multivariate_traffic_policy import ExperimentMultivariateTrafficPolicy
from ..types.experiment_results import ExperimentResults
from ..types.experiment_status import ExperimentStatus
from ..types.experiment_timeseries import ExperimentTimeseries
from ..types.experiment_type import ExperimentType
from ..types.experiment_whitelist_item import ExperimentWhitelistItem
from ..types.metric import Metric
from ..types.schedule import Schedule
from ..types.schedule_update import ScheduleUpdate
from ..types.shared_code_change import SharedCodeChange
from ..types.url_targeting import UrlTargeting
from ..types.variation import Variation
from ..types.variation_update import VariationUpdate
from .types.create_experiment_request_action import CreateExperimentRequestAction
from .types.experiment_update_whitelist_item import ExperimentUpdateWhitelistItem
from .types.get_experiment_results_csv_request_browser import GetExperimentResultsCsvRequestBrowser
from .types.get_experiment_results_csv_request_device import GetExperimentResultsCsvRequestDevice
from .types.get_experiment_results_csv_request_source import GetExperimentResultsCsvRequestSource
from .types.get_experiment_results_request_browser import GetExperimentResultsRequestBrowser
from .types.get_experiment_results_request_device import GetExperimentResultsRequestDevice
from .types.get_experiment_results_request_source import GetExperimentResultsRequestSource
from .types.get_experiment_timeseries_request_browser import GetExperimentTimeseriesRequestBrowser
from .types.get_experiment_timeseries_request_device import GetExperimentTimeseriesRequestDevice
from .types.get_experiment_timeseries_request_source import GetExperimentTimeseriesRequestSource
from .types.update_experiment_request_action import UpdateExperimentRequestAction
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawExperimentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_experiments(
        self,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        project_id: typing.Optional[int] = None,
        campaign_id: typing.Optional[int] = None,
        include_classic: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Experiment]]:
        """
        Get a list of all the Experiments by Project or Campaign. Either the <code>project_id</code> or <code>campaign_id</code> query parameter is required.

        Parameters
        ----------
        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        project_id : typing.Optional[int]
            The Project ID of the Project you would like to list all Experiments for. You have to either use this argument or the campaign_id argument

        campaign_id : typing.Optional[int]
            The Campaign ID of the Campaign you would like to list all Experiments for. You have to either use this argument or the project_id argument

        include_classic : typing.Optional[bool]
            Whether or not to include classic Experiments in the list of Experiments. If this parameter is not provided it will default to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Experiment]]
            Return all Experiments
        """
        _response = self._client_wrapper.httpx_client.request(
            "experiments",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
                "project_id": project_id,
                "campaign_id": campaign_id,
                "include_classic": include_classic,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Experiment],
                    parse_obj_as(
                        type_=typing.List[Experiment],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_experiment(
        self,
        *,
        project_id: int,
        action: typing.Optional[CreateExperimentRequestAction] = None,
        allocation_policy: typing.Optional[str] = OMIT,
        audience_conditions: typing.Optional[str] = OMIT,
        campaign_id: typing.Optional[int] = OMIT,
        changes: typing.Optional[typing.Sequence[SharedCodeChange]] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        earliest: typing.Optional[dt.datetime] = OMIT,
        environments: typing.Optional[typing.Dict[str, ExperimentEnvironment]] = OMIT,
        feature_id: typing.Optional[int] = OMIT,
        feature_key: typing.Optional[str] = OMIT,
        feature_name: typing.Optional[str] = OMIT,
        holdback: typing.Optional[int] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        key: typing.Optional[str] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        latest: typing.Optional[dt.datetime] = OMIT,
        metrics: typing.Optional[typing.Sequence[Metric]] = OMIT,
        multivariate_traffic_policy: typing.Optional[ExperimentMultivariateTrafficPolicy] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        results_token: typing.Optional[str] = OMIT,
        schedule: typing.Optional[Schedule] = OMIT,
        status: typing.Optional[ExperimentStatus] = OMIT,
        traffic_allocation: typing.Optional[int] = OMIT,
        type: typing.Optional[ExperimentType] = OMIT,
        url_targeting: typing.Optional[UrlTargeting] = OMIT,
        variations: typing.Optional[typing.Sequence[Variation]] = OMIT,
        whitelist: typing.Optional[typing.Sequence[ExperimentWhitelistItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Experiment]:
        """
        Create an Experiment in a Project

        Parameters
        ----------
        project_id : int
            The Project the Experiment is in

        action : typing.Optional[CreateExperimentRequestAction]
            Action to change the state of the experiment. `publish` saves and stages your experiment. If you have not started your experiment or the experiment is paused, your changes will not be visible to visitors when you publish. `start` makes your experiment live to all visitors who are in your targeted audience and changes the status to `running`. `pause` stops the experiment and changes the status to `paused`. No new visitors will see a `paused` experiment until you restart it. See [Differences among publish, start, and pause](https://help.optimizely.com/Get_Started/Differences_among_publish%2C_start%2C_and_pause) for details.

        allocation_policy : typing.Optional[str]
            Traffic allocation policy across variations in this experiment

        audience_conditions : typing.Optional[str]
            The audiences that should see this experiment. To target everyone, use the string "everyone" or omit this field. Multiple audiences can be combined with "and" or "or" using the same structure as audience conditions

        campaign_id : typing.Optional[int]
            For Personalization experiences, this ID corresponds to the parent Campaign. For standalone experiments this campaign_id does not correspond to a campaign object.

        changes : typing.Optional[typing.Sequence[SharedCodeChange]]
            Custom CSS or JavaScript that will run before all variations in the Experiment (for Experiments in Web Projects only)

        created : typing.Optional[dt.datetime]
            The time when the Experiment was initially created

        description : typing.Optional[str]
            The description or hypothesis for an Experiment

        earliest : typing.Optional[dt.datetime]
            The first time the Experiment was activated

        environments : typing.Optional[typing.Dict[str, ExperimentEnvironment]]
            String identifier for the Experiment's status in each Environment based on the environment key.

        feature_id : typing.Optional[int]
            The ID of a Feature to attach to the Experiment. This turns an Experiment into a Feature Test.

        feature_key : typing.Optional[str]
            The key for the Feature attached to the Experiment. Applies to Feature Tests only. Valid keys contain alphanumeric characters, hyphens, and underscores, and are limited to 64 characters.

        feature_name : typing.Optional[str]
            The feature flag name to display in the Optimizely app. Whitespaces and other non-alphanumeric characters allowed. Defaults to feature key if left empty.

        holdback : typing.Optional[int]
            Percent of traffic to exclude from the experiment, measured in basis points. 100 basis points = 1% traffic. For example, a value of 9900 would mean that 1% of visitors will be eligible for the experiment. This is only applicable for Web.

        id : typing.Optional[int]
            The unique identifier for the Experiment

        is_classic : typing.Optional[bool]
            Whether or not the Experiment is a classic Experiment. If true, the Experiment is read-only

        key : typing.Optional[str]
            Unique string identifier for this Experiment within the Project. Only applicable for Full Stack and Mobile projects.

        last_modified : typing.Optional[dt.datetime]
            The last time the Experiment was modified

        latest : typing.Optional[dt.datetime]
            The last time the Experiment was paused (not present if the Experiment is still running). For campaign experiences, this field represents the last time the Campaign was paused.

        metrics : typing.Optional[typing.Sequence[Metric]]
            An ordered list of metrics to track for the Experiment. Required for Web, Full Stack, and Mobile Experimentation. Not applicable for Web Personalization Experiences.

        multivariate_traffic_policy : typing.Optional[ExperimentMultivariateTrafficPolicy]
            For Experiments of  `multivariate` type, this specifies how the weights and statuses of combinations will be decided. In `full_factorial` mode, | combination weights are read-only, and are generated by multiplying together weights of section variations.

        name : typing.Optional[str]
            Name of the Experiment. Required for Web Experimentation. Optional for Web Personalization experiences and Full Stack experiments. Not applicable for Mobile Experiments.

        page_ids : typing.Optional[typing.Sequence[int]]
            A list of Page IDs used in the Experiment.  `url_targeting` or `page_ids`, but not both.

        results_token : typing.Optional[str]
            temporary token based on experiment id, used to access data platform services from other parts of the product

        schedule : typing.Optional[Schedule]

        status : typing.Optional[ExperimentStatus]
            Current state of the Experiment.<br> In Full Stack, this is the Experiment's state in the primary (production) environment.

        traffic_allocation : typing.Optional[int]
            Percent of traffic allocated for the experiment, measured in basis points. 100 basis points = 1% traffic. For example, a value of 5500 would mean that 55% of visitors will be eligible for the experiment. This is only applicable for Full Stack.

        type : typing.Optional[ExperimentType]
            Indicates whether this is an `a/b`, `multivariate`, `feature`, or `multiarmed_bandit` test or an experience within a `personalization` campaign. Note that the default for this field is `a/b`. If another test type is desired, populate this field with the appropriate string (from one of the possible values).

        url_targeting : typing.Optional[UrlTargeting]

        variations : typing.Optional[typing.Sequence[Variation]]
            A list of variations that each define an experience to show in the context of the Experiment for the purpose of comparison against each other

        whitelist : typing.Optional[typing.Sequence[ExperimentWhitelistItem]]
            A list containing the user IDs and variations of users who have been whitelisted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Experiment]
            Return the created Experiment
        """
        _response = self._client_wrapper.httpx_client.request(
            "experiments",
            method="POST",
            params={
                "action": action,
            },
            json={
                "allocation_policy": allocation_policy,
                "audience_conditions": audience_conditions,
                "campaign_id": campaign_id,
                "changes": convert_and_respect_annotation_metadata(
                    object_=changes, annotation=typing.Sequence[SharedCodeChange], direction="write"
                ),
                "created": created,
                "description": description,
                "earliest": earliest,
                "environments": convert_and_respect_annotation_metadata(
                    object_=environments, annotation=typing.Dict[str, ExperimentEnvironment], direction="write"
                ),
                "feature_id": feature_id,
                "feature_key": feature_key,
                "feature_name": feature_name,
                "holdback": holdback,
                "id": id,
                "is_classic": is_classic,
                "key": key,
                "last_modified": last_modified,
                "latest": latest,
                "metrics": convert_and_respect_annotation_metadata(
                    object_=metrics, annotation=typing.Sequence[Metric], direction="write"
                ),
                "multivariate_traffic_policy": multivariate_traffic_policy,
                "name": name,
                "page_ids": page_ids,
                "project_id": project_id,
                "results_token": results_token,
                "schedule": convert_and_respect_annotation_metadata(
                    object_=schedule, annotation=Schedule, direction="write"
                ),
                "status": status,
                "traffic_allocation": traffic_allocation,
                "type": type,
                "url_targeting": convert_and_respect_annotation_metadata(
                    object_=url_targeting, annotation=UrlTargeting, direction="write"
                ),
                "variations": convert_and_respect_annotation_metadata(
                    object_=variations, annotation=typing.Sequence[Variation], direction="write"
                ),
                "whitelist": convert_and_respect_annotation_metadata(
                    object_=whitelist, annotation=typing.Sequence[ExperimentWhitelistItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Experiment,
                    parse_obj_as(
                        type_=Experiment,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_experiment(
        self, experiment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Experiment]:
        """
        Get metadata for a single Experiment

        Parameters
        ----------
        experiment_id : int
            The Experiment ID of the Experiment you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Experiment]
            Return Experiment info
        """
        _response = self._client_wrapper.httpx_client.request(
            f"experiments/{encode_path_param(experiment_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Experiment,
                    parse_obj_as(
                        type_=Experiment,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_experiment(
        self, experiment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete Experiment by ID

        Parameters
        ----------
        experiment_id : int
            The Experiment ID of the Experiment you want to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"experiments/{encode_path_param(experiment_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_experiment(
        self,
        experiment_id: int,
        *,
        action: typing.Optional[UpdateExperimentRequestAction] = None,
        audience_conditions: typing.Optional[str] = OMIT,
        changes: typing.Optional[typing.Sequence[SharedCodeChange]] = OMIT,
        description: typing.Optional[str] = OMIT,
        environments: typing.Optional[typing.Dict[str, ExperimentEnvironmentUpdate]] = OMIT,
        feature_id: typing.Optional[int] = OMIT,
        holdback: typing.Optional[int] = OMIT,
        key: typing.Optional[str] = OMIT,
        metrics: typing.Optional[typing.Sequence[Metric]] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        schedule: typing.Optional[ScheduleUpdate] = OMIT,
        traffic_allocation: typing.Optional[int] = OMIT,
        url_targeting: typing.Optional[UrlTargeting] = OMIT,
        variations: typing.Optional[typing.Sequence[VariationUpdate]] = OMIT,
        whitelist: typing.Optional[typing.Sequence[ExperimentUpdateWhitelistItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Experiment]:
        """
        Update an Experiment by ID

        Parameters
        ----------
        experiment_id : int
            The Experiment ID of the Experiment you want to change

        action : typing.Optional[UpdateExperimentRequestAction]
            Action to change the state of the experiment. `publish` saves and stages your experiment. If you have not started your experiment or the experiment is paused, your changes will not be visible to visitors when you publish. `start` makes your experiment live to all visitors who are in your targeted audience and changes the status to `running`. `pause` stops the experiment and changes the status to `paused`. No new visitors will see a `paused` experiment until you restart it. See [Differences among publish, start, and pause](https://help.optimizely.com/Get_Started/Differences_among_publish%2C_start%2C_and_pause) for details. `resume` resumes the experiment from a paused status without publishing any new changes. Status will be `running`. `unarchive` unarchives an archived experiment. Status will be `paused`.

        audience_conditions : typing.Optional[str]
            The audiences that should see this experiment. To target everyone, use the string "everyone". Multiple audiences can be combined with "and" or "or" using the same structure as audience conditions

        changes : typing.Optional[typing.Sequence[SharedCodeChange]]
            Custom CSS or JavaScript that will run before all variations in the Experiment (for Experiments in Web Projects only)

        description : typing.Optional[str]
            The description or hypothesis for an Experiment

        environments : typing.Optional[typing.Dict[str, ExperimentEnvironmentUpdate]]
            String identifier for the Experiment's status in each Environment based on the environment key.

        feature_id : typing.Optional[int]
            The ID of a Feature to attach to the Experiment. This turns an Experiment into a Feature Test.

        holdback : typing.Optional[int]
            Percent of traffic to exclude from the experiment, measured in basis points. 100 basis points = 1% traffic. For example, a value of 9900 would mean that 1% of visitors will be eligible for the experiment. This is only applicable for Web.

        key : typing.Optional[str]
            Unique string identifier for this Experiment within the Project. Only applicable for Full Stack and Mobile projects.

        metrics : typing.Optional[typing.Sequence[Metric]]
            An ordered list of metrics to track for the Experiment

        name : typing.Optional[str]
            Name of the Experiment

        page_ids : typing.Optional[typing.Sequence[int]]
            A list of Page IDs used in the Experiment.  Only `url_targeting` or `page_ids` can be used when updating an experiment, but not both.

        schedule : typing.Optional[ScheduleUpdate]

        traffic_allocation : typing.Optional[int]
            Percent of traffic allocated for the experiment, measured in basis points. 100 basis points = 1% traffic. For example, a value of 5500 would mean that 55% of visitors will be eligible for the experiment. This is only applicable for Full Stack.

        url_targeting : typing.Optional[UrlTargeting]

        variations : typing.Optional[typing.Sequence[VariationUpdate]]
            List of IDs of all variations in the Experiment

        whitelist : typing.Optional[typing.Sequence[ExperimentUpdateWhitelistItem]]
            A list containing the user IDs and variations of users who have been whitelisted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Experiment]
            Successfully updated Experiment
        """
        _response = self._client_wrapper.httpx_client.request(
            f"experiments/{encode_path_param(experiment_id)}",
            method="PATCH",
            params={
                "action": action,
            },
            json={
                "audience_conditions": audience_conditions,
                "changes": convert_and_respect_annotation_metadata(
                    object_=changes, annotation=typing.Sequence[SharedCodeChange], direction="write"
                ),
                "description": description,
                "environments": convert_and_respect_annotation_metadata(
                    object_=environments, annotation=typing.Dict[str, ExperimentEnvironmentUpdate], direction="write"
                ),
                "feature_id": feature_id,
                "holdback": holdback,
                "key": key,
                "metrics": convert_and_respect_annotation_metadata(
                    object_=metrics, annotation=typing.Sequence[Metric], direction="write"
                ),
                "name": name,
                "page_ids": page_ids,
                "schedule": convert_and_respect_annotation_metadata(
                    object_=schedule, annotation=ScheduleUpdate, direction="write"
                ),
                "traffic_allocation": traffic_allocation,
                "url_targeting": convert_and_respect_annotation_metadata(
                    object_=url_targeting, annotation=UrlTargeting, direction="write"
                ),
                "variations": convert_and_respect_annotation_metadata(
                    object_=variations, annotation=typing.Sequence[VariationUpdate], direction="write"
                ),
                "whitelist": convert_and_respect_annotation_metadata(
                    object_=whitelist, annotation=typing.Sequence[ExperimentUpdateWhitelistItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Experiment,
                    parse_obj_as(
                        type_=Experiment,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_experiment_results(
        self,
        experiment_id: int,
        *,
        baseline_variation_id: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        browser: typing.Optional[GetExperimentResultsRequestBrowser] = None,
        device: typing.Optional[GetExperimentResultsRequestDevice] = None,
        source: typing.Optional[GetExperimentResultsRequestSource] = None,
        attribute_id: typing.Optional[int] = None,
        attribute_value: typing.Optional[str] = None,
        segment_conditions: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Optional[ExperimentResults]]:
        """
        Get results for a single Experiment

        Parameters
        ----------
        experiment_id : int
            The ID for the Experiment you want results for

        baseline_variation_id : typing.Optional[str]
            The ID of the variation to use as the baseline to compare against other variations. Defaults to the first variation if not provided. For an experience in a personalization campaign, the value can also be the string 'holdback'.

        start_time : typing.Optional[dt.datetime]
            The start time of the time interval (beginning time included) used to calculate the results over. If unspecified, defaults to the time that the Experiment was first activated. The start time will be rounded the smallest time modulo 5 minutes larger or equal to start_time.

        end_time : typing.Optional[dt.datetime]
            The end of the time interval (end time excluded) used to calculate results over. If unspecified, defaults to the current time if the Experiment is still running, otherwise defaults to the time the experiment was last active. The end time will be rounded to the largest time modulo 5 minutes smaller or equal to end_time. The end_time in the response may be earlier than requested if fresher results are not available yet. In this case, the results will continue to calculate in the background and subsequent requests will eventually return the full results.

        browser : typing.Optional[GetExperimentResultsRequestBrowser]
            Browser to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [device, source, attribute_id, attribute_value].

        device : typing.Optional[GetExperimentResultsRequestDevice]
            Device to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, source, attribute_id, attribute_value].

        source : typing.Optional[GetExperimentResultsRequestSource]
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
        HttpResponse[typing.Optional[ExperimentResults]]
            Return Experiment results
        """
        _response = self._client_wrapper.httpx_client.request(
            f"experiments/{encode_path_param(experiment_id)}/results",
            method="GET",
            params={
                "baseline_variation_id": baseline_variation_id,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "browser": browser,
                "device": device,
                "source": source,
                "attribute_id": attribute_id,
                "attribute_value": attribute_value,
                "segment_conditions": segment_conditions,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[ExperimentResults],
                    parse_obj_as(
                        type_=typing.Optional[ExperimentResults],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_experiment_timeseries(
        self,
        experiment_id: int,
        *,
        baseline_variation_id: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        browser: typing.Optional[GetExperimentTimeseriesRequestBrowser] = None,
        device: typing.Optional[GetExperimentTimeseriesRequestDevice] = None,
        source: typing.Optional[GetExperimentTimeseriesRequestSource] = None,
        attribute_id: typing.Optional[int] = None,
        attribute_value: typing.Optional[str] = None,
        segment_conditions: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Optional[ExperimentTimeseries]]:
        """
        (BETA) Get results time series for a single Experiment

        Parameters
        ----------
        experiment_id : int
            The ID for the Experiment you want results for

        baseline_variation_id : typing.Optional[str]
            The ID of the variation to use as the baseline to compare against other variations. Defaults to the first variation if not provided. For an experience in a personalization campaign, the value can also be the string 'holdback'.

        start_time : typing.Optional[dt.datetime]
            The start time of the time interval (beginning time included) used to calculate the results over. If unspecified, defaults to the time that the Experiment was first activated. The start time will be rounded the smallest time modulo 5 minutes larger or equal to start_time.

        end_time : typing.Optional[dt.datetime]
            The end of the time interval (end time excluded) used to calculate results over. If unspecified, defaults to the current time if the Experiment is still running, otherwise defaults to the time the experiment was last active. The end time will be rounded to the largest time modulo 5 minutes smaller or equal to end_time. The end_time in the response may be earlier than requested if fresher results are not available yet. In this case, the results will continue to calculate in the background and subsequent requests will eventually return the full results.

        browser : typing.Optional[GetExperimentTimeseriesRequestBrowser]
            Browser to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [device, source, attribute_id, attribute_value].

        device : typing.Optional[GetExperimentTimeseriesRequestDevice]
            Device to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, source, attribute_id, attribute_value].

        source : typing.Optional[GetExperimentTimeseriesRequestSource]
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
        HttpResponse[typing.Optional[ExperimentTimeseries]]
            Return Experiment results time series
        """
        _response = self._client_wrapper.httpx_client.request(
            f"experiments/{encode_path_param(experiment_id)}/timeseries",
            method="GET",
            params={
                "baseline_variation_id": baseline_variation_id,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "browser": browser,
                "device": device,
                "source": source,
                "attribute_id": attribute_id,
                "attribute_value": attribute_value,
                "segment_conditions": segment_conditions,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[ExperimentTimeseries],
                    parse_obj_as(
                        type_=typing.Optional[ExperimentTimeseries],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_experiment_results_csv(
        self,
        experiment_id: int,
        *,
        baseline_variation_id: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        browser: typing.Optional[GetExperimentResultsCsvRequestBrowser] = None,
        device: typing.Optional[GetExperimentResultsCsvRequestDevice] = None,
        source: typing.Optional[GetExperimentResultsCsvRequestSource] = None,
        attribute_id: typing.Optional[int] = None,
        attribute_value: typing.Optional[str] = None,
        segment_conditions: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        (BETA) Get results for a single Experiment as a CSV

        Parameters
        ----------
        experiment_id : int
            The ID for the Experiment you want results for

        baseline_variation_id : typing.Optional[str]
            The ID of the variation to use as the baseline to compare against other variations. Defaults to the first variation if not provided. For an experience in a personalization campaign, the value can also be the string 'holdback'.

        start_time : typing.Optional[dt.datetime]
            The start time of the time interval (beginning time included) used to calculate the results over. If unspecified, defaults to the time that the Experiment was first activated. The start time will be rounded the smallest time modulo 5 minutes larger or equal to start_time.

        end_time : typing.Optional[dt.datetime]
            The end of the time interval (end time excluded) used to calculate results over. If unspecified, defaults to the current time if the Experiment is still running, otherwise defaults to the time the experiment was last active. The end time will be rounded to the largest time modulo 5 minutes smaller or equal to end_time. The end_time in the response may be earlier than requested if fresher results are not available yet. In this case, the results will continue to calculate in the background and subsequent requests will eventually return the full results.

        browser : typing.Optional[GetExperimentResultsCsvRequestBrowser]
            Browser to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [device, source, attribute_id, attribute_value].

        device : typing.Optional[GetExperimentResultsCsvRequestDevice]
            Device to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, source, attribute_id, attribute_value].

        source : typing.Optional[GetExperimentResultsCsvRequestSource]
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"export/experiments/{encode_path_param(experiment_id)}/results/csv",
            method="GET",
            params={
                "baseline_variation_id": baseline_variation_id,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "browser": browser,
                "device": device,
                "source": source,
                "attribute_id": attribute_id,
                "attribute_value": attribute_value,
                "segment_conditions": segment_conditions,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawExperimentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_experiments(
        self,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        project_id: typing.Optional[int] = None,
        campaign_id: typing.Optional[int] = None,
        include_classic: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Experiment]]:
        """
        Get a list of all the Experiments by Project or Campaign. Either the <code>project_id</code> or <code>campaign_id</code> query parameter is required.

        Parameters
        ----------
        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        project_id : typing.Optional[int]
            The Project ID of the Project you would like to list all Experiments for. You have to either use this argument or the campaign_id argument

        campaign_id : typing.Optional[int]
            The Campaign ID of the Campaign you would like to list all Experiments for. You have to either use this argument or the project_id argument

        include_classic : typing.Optional[bool]
            Whether or not to include classic Experiments in the list of Experiments. If this parameter is not provided it will default to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Experiment]]
            Return all Experiments
        """
        _response = await self._client_wrapper.httpx_client.request(
            "experiments",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
                "project_id": project_id,
                "campaign_id": campaign_id,
                "include_classic": include_classic,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Experiment],
                    parse_obj_as(
                        type_=typing.List[Experiment],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_experiment(
        self,
        *,
        project_id: int,
        action: typing.Optional[CreateExperimentRequestAction] = None,
        allocation_policy: typing.Optional[str] = OMIT,
        audience_conditions: typing.Optional[str] = OMIT,
        campaign_id: typing.Optional[int] = OMIT,
        changes: typing.Optional[typing.Sequence[SharedCodeChange]] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        earliest: typing.Optional[dt.datetime] = OMIT,
        environments: typing.Optional[typing.Dict[str, ExperimentEnvironment]] = OMIT,
        feature_id: typing.Optional[int] = OMIT,
        feature_key: typing.Optional[str] = OMIT,
        feature_name: typing.Optional[str] = OMIT,
        holdback: typing.Optional[int] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        key: typing.Optional[str] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        latest: typing.Optional[dt.datetime] = OMIT,
        metrics: typing.Optional[typing.Sequence[Metric]] = OMIT,
        multivariate_traffic_policy: typing.Optional[ExperimentMultivariateTrafficPolicy] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        results_token: typing.Optional[str] = OMIT,
        schedule: typing.Optional[Schedule] = OMIT,
        status: typing.Optional[ExperimentStatus] = OMIT,
        traffic_allocation: typing.Optional[int] = OMIT,
        type: typing.Optional[ExperimentType] = OMIT,
        url_targeting: typing.Optional[UrlTargeting] = OMIT,
        variations: typing.Optional[typing.Sequence[Variation]] = OMIT,
        whitelist: typing.Optional[typing.Sequence[ExperimentWhitelistItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Experiment]:
        """
        Create an Experiment in a Project

        Parameters
        ----------
        project_id : int
            The Project the Experiment is in

        action : typing.Optional[CreateExperimentRequestAction]
            Action to change the state of the experiment. `publish` saves and stages your experiment. If you have not started your experiment or the experiment is paused, your changes will not be visible to visitors when you publish. `start` makes your experiment live to all visitors who are in your targeted audience and changes the status to `running`. `pause` stops the experiment and changes the status to `paused`. No new visitors will see a `paused` experiment until you restart it. See [Differences among publish, start, and pause](https://help.optimizely.com/Get_Started/Differences_among_publish%2C_start%2C_and_pause) for details.

        allocation_policy : typing.Optional[str]
            Traffic allocation policy across variations in this experiment

        audience_conditions : typing.Optional[str]
            The audiences that should see this experiment. To target everyone, use the string "everyone" or omit this field. Multiple audiences can be combined with "and" or "or" using the same structure as audience conditions

        campaign_id : typing.Optional[int]
            For Personalization experiences, this ID corresponds to the parent Campaign. For standalone experiments this campaign_id does not correspond to a campaign object.

        changes : typing.Optional[typing.Sequence[SharedCodeChange]]
            Custom CSS or JavaScript that will run before all variations in the Experiment (for Experiments in Web Projects only)

        created : typing.Optional[dt.datetime]
            The time when the Experiment was initially created

        description : typing.Optional[str]
            The description or hypothesis for an Experiment

        earliest : typing.Optional[dt.datetime]
            The first time the Experiment was activated

        environments : typing.Optional[typing.Dict[str, ExperimentEnvironment]]
            String identifier for the Experiment's status in each Environment based on the environment key.

        feature_id : typing.Optional[int]
            The ID of a Feature to attach to the Experiment. This turns an Experiment into a Feature Test.

        feature_key : typing.Optional[str]
            The key for the Feature attached to the Experiment. Applies to Feature Tests only. Valid keys contain alphanumeric characters, hyphens, and underscores, and are limited to 64 characters.

        feature_name : typing.Optional[str]
            The feature flag name to display in the Optimizely app. Whitespaces and other non-alphanumeric characters allowed. Defaults to feature key if left empty.

        holdback : typing.Optional[int]
            Percent of traffic to exclude from the experiment, measured in basis points. 100 basis points = 1% traffic. For example, a value of 9900 would mean that 1% of visitors will be eligible for the experiment. This is only applicable for Web.

        id : typing.Optional[int]
            The unique identifier for the Experiment

        is_classic : typing.Optional[bool]
            Whether or not the Experiment is a classic Experiment. If true, the Experiment is read-only

        key : typing.Optional[str]
            Unique string identifier for this Experiment within the Project. Only applicable for Full Stack and Mobile projects.

        last_modified : typing.Optional[dt.datetime]
            The last time the Experiment was modified

        latest : typing.Optional[dt.datetime]
            The last time the Experiment was paused (not present if the Experiment is still running). For campaign experiences, this field represents the last time the Campaign was paused.

        metrics : typing.Optional[typing.Sequence[Metric]]
            An ordered list of metrics to track for the Experiment. Required for Web, Full Stack, and Mobile Experimentation. Not applicable for Web Personalization Experiences.

        multivariate_traffic_policy : typing.Optional[ExperimentMultivariateTrafficPolicy]
            For Experiments of  `multivariate` type, this specifies how the weights and statuses of combinations will be decided. In `full_factorial` mode, | combination weights are read-only, and are generated by multiplying together weights of section variations.

        name : typing.Optional[str]
            Name of the Experiment. Required for Web Experimentation. Optional for Web Personalization experiences and Full Stack experiments. Not applicable for Mobile Experiments.

        page_ids : typing.Optional[typing.Sequence[int]]
            A list of Page IDs used in the Experiment.  `url_targeting` or `page_ids`, but not both.

        results_token : typing.Optional[str]
            temporary token based on experiment id, used to access data platform services from other parts of the product

        schedule : typing.Optional[Schedule]

        status : typing.Optional[ExperimentStatus]
            Current state of the Experiment.<br> In Full Stack, this is the Experiment's state in the primary (production) environment.

        traffic_allocation : typing.Optional[int]
            Percent of traffic allocated for the experiment, measured in basis points. 100 basis points = 1% traffic. For example, a value of 5500 would mean that 55% of visitors will be eligible for the experiment. This is only applicable for Full Stack.

        type : typing.Optional[ExperimentType]
            Indicates whether this is an `a/b`, `multivariate`, `feature`, or `multiarmed_bandit` test or an experience within a `personalization` campaign. Note that the default for this field is `a/b`. If another test type is desired, populate this field with the appropriate string (from one of the possible values).

        url_targeting : typing.Optional[UrlTargeting]

        variations : typing.Optional[typing.Sequence[Variation]]
            A list of variations that each define an experience to show in the context of the Experiment for the purpose of comparison against each other

        whitelist : typing.Optional[typing.Sequence[ExperimentWhitelistItem]]
            A list containing the user IDs and variations of users who have been whitelisted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Experiment]
            Return the created Experiment
        """
        _response = await self._client_wrapper.httpx_client.request(
            "experiments",
            method="POST",
            params={
                "action": action,
            },
            json={
                "allocation_policy": allocation_policy,
                "audience_conditions": audience_conditions,
                "campaign_id": campaign_id,
                "changes": convert_and_respect_annotation_metadata(
                    object_=changes, annotation=typing.Sequence[SharedCodeChange], direction="write"
                ),
                "created": created,
                "description": description,
                "earliest": earliest,
                "environments": convert_and_respect_annotation_metadata(
                    object_=environments, annotation=typing.Dict[str, ExperimentEnvironment], direction="write"
                ),
                "feature_id": feature_id,
                "feature_key": feature_key,
                "feature_name": feature_name,
                "holdback": holdback,
                "id": id,
                "is_classic": is_classic,
                "key": key,
                "last_modified": last_modified,
                "latest": latest,
                "metrics": convert_and_respect_annotation_metadata(
                    object_=metrics, annotation=typing.Sequence[Metric], direction="write"
                ),
                "multivariate_traffic_policy": multivariate_traffic_policy,
                "name": name,
                "page_ids": page_ids,
                "project_id": project_id,
                "results_token": results_token,
                "schedule": convert_and_respect_annotation_metadata(
                    object_=schedule, annotation=Schedule, direction="write"
                ),
                "status": status,
                "traffic_allocation": traffic_allocation,
                "type": type,
                "url_targeting": convert_and_respect_annotation_metadata(
                    object_=url_targeting, annotation=UrlTargeting, direction="write"
                ),
                "variations": convert_and_respect_annotation_metadata(
                    object_=variations, annotation=typing.Sequence[Variation], direction="write"
                ),
                "whitelist": convert_and_respect_annotation_metadata(
                    object_=whitelist, annotation=typing.Sequence[ExperimentWhitelistItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Experiment,
                    parse_obj_as(
                        type_=Experiment,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_experiment(
        self, experiment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Experiment]:
        """
        Get metadata for a single Experiment

        Parameters
        ----------
        experiment_id : int
            The Experiment ID of the Experiment you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Experiment]
            Return Experiment info
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"experiments/{encode_path_param(experiment_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Experiment,
                    parse_obj_as(
                        type_=Experiment,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_experiment(
        self, experiment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete Experiment by ID

        Parameters
        ----------
        experiment_id : int
            The Experiment ID of the Experiment you want to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"experiments/{encode_path_param(experiment_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_experiment(
        self,
        experiment_id: int,
        *,
        action: typing.Optional[UpdateExperimentRequestAction] = None,
        audience_conditions: typing.Optional[str] = OMIT,
        changes: typing.Optional[typing.Sequence[SharedCodeChange]] = OMIT,
        description: typing.Optional[str] = OMIT,
        environments: typing.Optional[typing.Dict[str, ExperimentEnvironmentUpdate]] = OMIT,
        feature_id: typing.Optional[int] = OMIT,
        holdback: typing.Optional[int] = OMIT,
        key: typing.Optional[str] = OMIT,
        metrics: typing.Optional[typing.Sequence[Metric]] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        schedule: typing.Optional[ScheduleUpdate] = OMIT,
        traffic_allocation: typing.Optional[int] = OMIT,
        url_targeting: typing.Optional[UrlTargeting] = OMIT,
        variations: typing.Optional[typing.Sequence[VariationUpdate]] = OMIT,
        whitelist: typing.Optional[typing.Sequence[ExperimentUpdateWhitelistItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Experiment]:
        """
        Update an Experiment by ID

        Parameters
        ----------
        experiment_id : int
            The Experiment ID of the Experiment you want to change

        action : typing.Optional[UpdateExperimentRequestAction]
            Action to change the state of the experiment. `publish` saves and stages your experiment. If you have not started your experiment or the experiment is paused, your changes will not be visible to visitors when you publish. `start` makes your experiment live to all visitors who are in your targeted audience and changes the status to `running`. `pause` stops the experiment and changes the status to `paused`. No new visitors will see a `paused` experiment until you restart it. See [Differences among publish, start, and pause](https://help.optimizely.com/Get_Started/Differences_among_publish%2C_start%2C_and_pause) for details. `resume` resumes the experiment from a paused status without publishing any new changes. Status will be `running`. `unarchive` unarchives an archived experiment. Status will be `paused`.

        audience_conditions : typing.Optional[str]
            The audiences that should see this experiment. To target everyone, use the string "everyone". Multiple audiences can be combined with "and" or "or" using the same structure as audience conditions

        changes : typing.Optional[typing.Sequence[SharedCodeChange]]
            Custom CSS or JavaScript that will run before all variations in the Experiment (for Experiments in Web Projects only)

        description : typing.Optional[str]
            The description or hypothesis for an Experiment

        environments : typing.Optional[typing.Dict[str, ExperimentEnvironmentUpdate]]
            String identifier for the Experiment's status in each Environment based on the environment key.

        feature_id : typing.Optional[int]
            The ID of a Feature to attach to the Experiment. This turns an Experiment into a Feature Test.

        holdback : typing.Optional[int]
            Percent of traffic to exclude from the experiment, measured in basis points. 100 basis points = 1% traffic. For example, a value of 9900 would mean that 1% of visitors will be eligible for the experiment. This is only applicable for Web.

        key : typing.Optional[str]
            Unique string identifier for this Experiment within the Project. Only applicable for Full Stack and Mobile projects.

        metrics : typing.Optional[typing.Sequence[Metric]]
            An ordered list of metrics to track for the Experiment

        name : typing.Optional[str]
            Name of the Experiment

        page_ids : typing.Optional[typing.Sequence[int]]
            A list of Page IDs used in the Experiment.  Only `url_targeting` or `page_ids` can be used when updating an experiment, but not both.

        schedule : typing.Optional[ScheduleUpdate]

        traffic_allocation : typing.Optional[int]
            Percent of traffic allocated for the experiment, measured in basis points. 100 basis points = 1% traffic. For example, a value of 5500 would mean that 55% of visitors will be eligible for the experiment. This is only applicable for Full Stack.

        url_targeting : typing.Optional[UrlTargeting]

        variations : typing.Optional[typing.Sequence[VariationUpdate]]
            List of IDs of all variations in the Experiment

        whitelist : typing.Optional[typing.Sequence[ExperimentUpdateWhitelistItem]]
            A list containing the user IDs and variations of users who have been whitelisted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Experiment]
            Successfully updated Experiment
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"experiments/{encode_path_param(experiment_id)}",
            method="PATCH",
            params={
                "action": action,
            },
            json={
                "audience_conditions": audience_conditions,
                "changes": convert_and_respect_annotation_metadata(
                    object_=changes, annotation=typing.Sequence[SharedCodeChange], direction="write"
                ),
                "description": description,
                "environments": convert_and_respect_annotation_metadata(
                    object_=environments, annotation=typing.Dict[str, ExperimentEnvironmentUpdate], direction="write"
                ),
                "feature_id": feature_id,
                "holdback": holdback,
                "key": key,
                "metrics": convert_and_respect_annotation_metadata(
                    object_=metrics, annotation=typing.Sequence[Metric], direction="write"
                ),
                "name": name,
                "page_ids": page_ids,
                "schedule": convert_and_respect_annotation_metadata(
                    object_=schedule, annotation=ScheduleUpdate, direction="write"
                ),
                "traffic_allocation": traffic_allocation,
                "url_targeting": convert_and_respect_annotation_metadata(
                    object_=url_targeting, annotation=UrlTargeting, direction="write"
                ),
                "variations": convert_and_respect_annotation_metadata(
                    object_=variations, annotation=typing.Sequence[VariationUpdate], direction="write"
                ),
                "whitelist": convert_and_respect_annotation_metadata(
                    object_=whitelist, annotation=typing.Sequence[ExperimentUpdateWhitelistItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Experiment,
                    parse_obj_as(
                        type_=Experiment,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_experiment_results(
        self,
        experiment_id: int,
        *,
        baseline_variation_id: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        browser: typing.Optional[GetExperimentResultsRequestBrowser] = None,
        device: typing.Optional[GetExperimentResultsRequestDevice] = None,
        source: typing.Optional[GetExperimentResultsRequestSource] = None,
        attribute_id: typing.Optional[int] = None,
        attribute_value: typing.Optional[str] = None,
        segment_conditions: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Optional[ExperimentResults]]:
        """
        Get results for a single Experiment

        Parameters
        ----------
        experiment_id : int
            The ID for the Experiment you want results for

        baseline_variation_id : typing.Optional[str]
            The ID of the variation to use as the baseline to compare against other variations. Defaults to the first variation if not provided. For an experience in a personalization campaign, the value can also be the string 'holdback'.

        start_time : typing.Optional[dt.datetime]
            The start time of the time interval (beginning time included) used to calculate the results over. If unspecified, defaults to the time that the Experiment was first activated. The start time will be rounded the smallest time modulo 5 minutes larger or equal to start_time.

        end_time : typing.Optional[dt.datetime]
            The end of the time interval (end time excluded) used to calculate results over. If unspecified, defaults to the current time if the Experiment is still running, otherwise defaults to the time the experiment was last active. The end time will be rounded to the largest time modulo 5 minutes smaller or equal to end_time. The end_time in the response may be earlier than requested if fresher results are not available yet. In this case, the results will continue to calculate in the background and subsequent requests will eventually return the full results.

        browser : typing.Optional[GetExperimentResultsRequestBrowser]
            Browser to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [device, source, attribute_id, attribute_value].

        device : typing.Optional[GetExperimentResultsRequestDevice]
            Device to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, source, attribute_id, attribute_value].

        source : typing.Optional[GetExperimentResultsRequestSource]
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
        AsyncHttpResponse[typing.Optional[ExperimentResults]]
            Return Experiment results
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"experiments/{encode_path_param(experiment_id)}/results",
            method="GET",
            params={
                "baseline_variation_id": baseline_variation_id,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "browser": browser,
                "device": device,
                "source": source,
                "attribute_id": attribute_id,
                "attribute_value": attribute_value,
                "segment_conditions": segment_conditions,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[ExperimentResults],
                    parse_obj_as(
                        type_=typing.Optional[ExperimentResults],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_experiment_timeseries(
        self,
        experiment_id: int,
        *,
        baseline_variation_id: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        browser: typing.Optional[GetExperimentTimeseriesRequestBrowser] = None,
        device: typing.Optional[GetExperimentTimeseriesRequestDevice] = None,
        source: typing.Optional[GetExperimentTimeseriesRequestSource] = None,
        attribute_id: typing.Optional[int] = None,
        attribute_value: typing.Optional[str] = None,
        segment_conditions: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Optional[ExperimentTimeseries]]:
        """
        (BETA) Get results time series for a single Experiment

        Parameters
        ----------
        experiment_id : int
            The ID for the Experiment you want results for

        baseline_variation_id : typing.Optional[str]
            The ID of the variation to use as the baseline to compare against other variations. Defaults to the first variation if not provided. For an experience in a personalization campaign, the value can also be the string 'holdback'.

        start_time : typing.Optional[dt.datetime]
            The start time of the time interval (beginning time included) used to calculate the results over. If unspecified, defaults to the time that the Experiment was first activated. The start time will be rounded the smallest time modulo 5 minutes larger or equal to start_time.

        end_time : typing.Optional[dt.datetime]
            The end of the time interval (end time excluded) used to calculate results over. If unspecified, defaults to the current time if the Experiment is still running, otherwise defaults to the time the experiment was last active. The end time will be rounded to the largest time modulo 5 minutes smaller or equal to end_time. The end_time in the response may be earlier than requested if fresher results are not available yet. In this case, the results will continue to calculate in the background and subsequent requests will eventually return the full results.

        browser : typing.Optional[GetExperimentTimeseriesRequestBrowser]
            Browser to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [device, source, attribute_id, attribute_value].

        device : typing.Optional[GetExperimentTimeseriesRequestDevice]
            Device to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, source, attribute_id, attribute_value].

        source : typing.Optional[GetExperimentTimeseriesRequestSource]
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
        AsyncHttpResponse[typing.Optional[ExperimentTimeseries]]
            Return Experiment results time series
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"experiments/{encode_path_param(experiment_id)}/timeseries",
            method="GET",
            params={
                "baseline_variation_id": baseline_variation_id,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "browser": browser,
                "device": device,
                "source": source,
                "attribute_id": attribute_id,
                "attribute_value": attribute_value,
                "segment_conditions": segment_conditions,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[ExperimentTimeseries],
                    parse_obj_as(
                        type_=typing.Optional[ExperimentTimeseries],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_experiment_results_csv(
        self,
        experiment_id: int,
        *,
        baseline_variation_id: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        browser: typing.Optional[GetExperimentResultsCsvRequestBrowser] = None,
        device: typing.Optional[GetExperimentResultsCsvRequestDevice] = None,
        source: typing.Optional[GetExperimentResultsCsvRequestSource] = None,
        attribute_id: typing.Optional[int] = None,
        attribute_value: typing.Optional[str] = None,
        segment_conditions: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        (BETA) Get results for a single Experiment as a CSV

        Parameters
        ----------
        experiment_id : int
            The ID for the Experiment you want results for

        baseline_variation_id : typing.Optional[str]
            The ID of the variation to use as the baseline to compare against other variations. Defaults to the first variation if not provided. For an experience in a personalization campaign, the value can also be the string 'holdback'.

        start_time : typing.Optional[dt.datetime]
            The start time of the time interval (beginning time included) used to calculate the results over. If unspecified, defaults to the time that the Experiment was first activated. The start time will be rounded the smallest time modulo 5 minutes larger or equal to start_time.

        end_time : typing.Optional[dt.datetime]
            The end of the time interval (end time excluded) used to calculate results over. If unspecified, defaults to the current time if the Experiment is still running, otherwise defaults to the time the experiment was last active. The end time will be rounded to the largest time modulo 5 minutes smaller or equal to end_time. The end_time in the response may be earlier than requested if fresher results are not available yet. In this case, the results will continue to calculate in the background and subsequent requests will eventually return the full results.

        browser : typing.Optional[GetExperimentResultsCsvRequestBrowser]
            Browser to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [device, source, attribute_id, attribute_value].

        device : typing.Optional[GetExperimentResultsCsvRequestDevice]
            Device to segment results by. This parameter must not be sent with any other segmentation parameters, i.e. any parameters in [browser, source, attribute_id, attribute_value].

        source : typing.Optional[GetExperimentResultsCsvRequestSource]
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"export/experiments/{encode_path_param(experiment_id)}/results/csv",
            method="GET",
            params={
                "baseline_variation_id": baseline_variation_id,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "browser": browser,
                "device": device,
                "source": source,
                "attribute_id": attribute_id,
                "attribute_value": attribute_value,
                "segment_conditions": segment_conditions,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
