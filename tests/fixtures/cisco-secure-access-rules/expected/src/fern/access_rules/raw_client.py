

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.get_application_lists400response import GetApplicationLists400Response
from ..types.get_application_lists401response import GetApplicationLists401Response
from ..types.get_application_lists403response import GetApplicationLists403Response
from ..types.get_application_lists404response import GetApplicationLists404Response
from ..types.get_application_lists500response import GetApplicationLists500Response
from ..types.regions import Regions
from ..types.rule import Rule
from ..types.rule_action import RuleAction
from ..types.rule_conditions_inner import RuleConditionsInner
from ..types.rule_filters import RuleFilters
from ..types.rule_id import RuleId
from ..types.rule_settings_inner import RuleSettingsInner
from ..types.rules import Rules
from ..types.rules_response import RulesResponse
from .types.put_rules_request_properties_item import PutRulesRequestPropertiesItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAccessRulesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_rules(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        rule_name: typing.Optional[str] = None,
        filters: typing.Optional[RuleFilters] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Rules]:
        """
        List the rules in the policy for the organization.

        Parameters
        ----------
        offset : typing.Optional[int]
            The place to start reading in the collection. The default value is `0`.
            For example, the offset of the first page in the collection is `0`.
            If the limit is 10, the offset for next page is `10`.

        limit : typing.Optional[int]
            Set the number of items on a page. The maximum items that are allowed on a page in the response are 1000.

        rule_name : typing.Optional[str]
            Filter the rules using the name of the rule or a sequence of characters found in the rule name.

        filters : typing.Optional[RuleFilters]
            Filter the rules by one or more properties.
            Filter on: `ruleName`, `ruleDescription`, `ruleIsEnabled`, `ruleIsDefault`, `ruleAction`, `attributeName` and `attributeValue`, `settingName` and `settingValue`,
            `rulePriority`, `destinations`, `sources`, `ruleConditions`.
            Specify the properties in the JSON format.
            **Note:** Filter on either `ruleConditions` or the `sources` and `destinations` properties, but not both sets of properties.

            Example:

            ```
            {
              "destinations": [
                "umbrella.destination.destination_list_ids": "*"
              ],
              "sources": [
                "umbrella.source.identity_ids": "*"
              ],
              "rulePriority": "1,2,3"
            }
            ```

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rules]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "rules",
            method="GET",
            params={
                "offset": offset,
                "limit": limit,
                "ruleName": rule_name,
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=RuleFilters, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rules,
                    parse_obj_as(
                        type_=Rules,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def add_rule(
        self,
        *,
        rule_name: str,
        rule_action: RuleAction,
        rule_conditions: typing.Sequence[RuleConditionsInner],
        rule_settings: typing.Sequence[RuleSettingsInner],
        rule_description: typing.Optional[str] = OMIT,
        rule_priority: typing.Optional[int] = OMIT,
        rule_is_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Rule]:
        """
        Create a rule on the policy for the organization.

        Parameters
        ----------
        rule_name : str
            The name of the rule. The name must be unique across all rules for the organization's policy.
            The name can have no more than 256 characters.

        rule_action : RuleAction

        rule_conditions : typing.Sequence[RuleConditionsInner]
            The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.

        rule_settings : typing.Sequence[RuleSettingsInner]
            The list of settings on a rule.

        rule_description : typing.Optional[str]
            The meaningful information about the rule. The description can have no more than 256 characters.

        rule_priority : typing.Optional[int]
            The positive integer that represents the priority of the rule.
            The priority is unique across all rules on the policy for the organization.

        rule_is_enabled : typing.Optional[bool]
            Specifies whether the rule is enabled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rule]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "rules",
            method="POST",
            json={
                "ruleName": rule_name,
                "ruleDescription": rule_description,
                "ruleAction": rule_action,
                "rulePriority": rule_priority,
                "ruleIsEnabled": rule_is_enabled,
                "ruleConditions": convert_and_respect_annotation_metadata(
                    object_=rule_conditions, annotation=typing.Sequence[RuleConditionsInner], direction="write"
                ),
                "ruleSettings": convert_and_respect_annotation_metadata(
                    object_=rule_settings, annotation=typing.Sequence[RuleSettingsInner], direction="write"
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
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def put_rules(
        self,
        *,
        rule_ids: typing.Sequence[RuleId],
        properties: typing.Sequence[PutRulesRequestPropertiesItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RulesResponse]:
        """
        Enable or disable the rules on the policy.

        Parameters
        ----------
        rule_ids : typing.Sequence[RuleId]
            The list of rule IDs for the rules. Set the `rulesIsEnabled` property on these rules.

        properties : typing.Sequence[PutRulesRequestPropertiesItem]
            The list of the `ruleIsEnabled` setting for the rules.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RulesResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "rules",
            method="PUT",
            json={
                "ruleIds": rule_ids,
                "properties": convert_and_respect_annotation_metadata(
                    object_=properties, annotation=typing.Sequence[PutRulesRequestPropertiesItem], direction="write"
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
                    RulesResponse,
                    parse_obj_as(
                        type_=RulesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def get_rule(self, rule_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Rule]:
        """
        Get the details about the rule.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rule]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rules/{encode_path_param(rule_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def put_rule(
        self,
        rule_id: int,
        *,
        rule_name: str,
        rule_action: RuleAction,
        rule_priority: int,
        rule_conditions: typing.Sequence[RuleConditionsInner],
        rule_settings: typing.Sequence[RuleSettingsInner],
        rule_description: typing.Optional[str] = OMIT,
        rule_is_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Rule]:
        """
        Update the properties on the rule.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        rule_name : str
            The name of the rule. The name must be unique across all rules for the organization's policy.
            The name can have no more than 256 characters.

        rule_action : RuleAction

        rule_priority : int
            The positive integer that represents the priority of the rule.
            The priority is unique across all rules on the policy for the organization.

        rule_conditions : typing.Sequence[RuleConditionsInner]
            The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.

        rule_settings : typing.Sequence[RuleSettingsInner]
            The list of settings on a rule.

        rule_description : typing.Optional[str]
            The meaningful information about the rule. The description can have no more than 256 characters.

        rule_is_enabled : typing.Optional[bool]
            Specifies whether the rule is enabled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rule]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rules/{encode_path_param(rule_id)}",
            method="PUT",
            json={
                "ruleName": rule_name,
                "ruleDescription": rule_description,
                "ruleAction": rule_action,
                "rulePriority": rule_priority,
                "ruleIsEnabled": rule_is_enabled,
                "ruleConditions": convert_and_respect_annotation_metadata(
                    object_=rule_conditions, annotation=typing.Sequence[RuleConditionsInner], direction="write"
                ),
                "ruleSettings": convert_and_respect_annotation_metadata(
                    object_=rule_settings, annotation=typing.Sequence[RuleSettingsInner], direction="write"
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
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def delete_rule(
        self, rule_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a rule on the policy for the organization.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rules/{encode_path_param(rule_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def get_regional_locations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Regions]:
        """
        List the regional information for the continents and countries.
        You can use the country code to create a block on the traffic defined in an internet access rule.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Regions]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "geolocations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Regions,
                    parse_obj_as(
                        type_=Regions,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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


class AsyncRawAccessRulesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_rules(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        rule_name: typing.Optional[str] = None,
        filters: typing.Optional[RuleFilters] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Rules]:
        """
        List the rules in the policy for the organization.

        Parameters
        ----------
        offset : typing.Optional[int]
            The place to start reading in the collection. The default value is `0`.
            For example, the offset of the first page in the collection is `0`.
            If the limit is 10, the offset for next page is `10`.

        limit : typing.Optional[int]
            Set the number of items on a page. The maximum items that are allowed on a page in the response are 1000.

        rule_name : typing.Optional[str]
            Filter the rules using the name of the rule or a sequence of characters found in the rule name.

        filters : typing.Optional[RuleFilters]
            Filter the rules by one or more properties.
            Filter on: `ruleName`, `ruleDescription`, `ruleIsEnabled`, `ruleIsDefault`, `ruleAction`, `attributeName` and `attributeValue`, `settingName` and `settingValue`,
            `rulePriority`, `destinations`, `sources`, `ruleConditions`.
            Specify the properties in the JSON format.
            **Note:** Filter on either `ruleConditions` or the `sources` and `destinations` properties, but not both sets of properties.

            Example:

            ```
            {
              "destinations": [
                "umbrella.destination.destination_list_ids": "*"
              ],
              "sources": [
                "umbrella.source.identity_ids": "*"
              ],
              "rulePriority": "1,2,3"
            }
            ```

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rules]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "rules",
            method="GET",
            params={
                "offset": offset,
                "limit": limit,
                "ruleName": rule_name,
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=RuleFilters, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rules,
                    parse_obj_as(
                        type_=Rules,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def add_rule(
        self,
        *,
        rule_name: str,
        rule_action: RuleAction,
        rule_conditions: typing.Sequence[RuleConditionsInner],
        rule_settings: typing.Sequence[RuleSettingsInner],
        rule_description: typing.Optional[str] = OMIT,
        rule_priority: typing.Optional[int] = OMIT,
        rule_is_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Rule]:
        """
        Create a rule on the policy for the organization.

        Parameters
        ----------
        rule_name : str
            The name of the rule. The name must be unique across all rules for the organization's policy.
            The name can have no more than 256 characters.

        rule_action : RuleAction

        rule_conditions : typing.Sequence[RuleConditionsInner]
            The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.

        rule_settings : typing.Sequence[RuleSettingsInner]
            The list of settings on a rule.

        rule_description : typing.Optional[str]
            The meaningful information about the rule. The description can have no more than 256 characters.

        rule_priority : typing.Optional[int]
            The positive integer that represents the priority of the rule.
            The priority is unique across all rules on the policy for the organization.

        rule_is_enabled : typing.Optional[bool]
            Specifies whether the rule is enabled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rule]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "rules",
            method="POST",
            json={
                "ruleName": rule_name,
                "ruleDescription": rule_description,
                "ruleAction": rule_action,
                "rulePriority": rule_priority,
                "ruleIsEnabled": rule_is_enabled,
                "ruleConditions": convert_and_respect_annotation_metadata(
                    object_=rule_conditions, annotation=typing.Sequence[RuleConditionsInner], direction="write"
                ),
                "ruleSettings": convert_and_respect_annotation_metadata(
                    object_=rule_settings, annotation=typing.Sequence[RuleSettingsInner], direction="write"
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
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def put_rules(
        self,
        *,
        rule_ids: typing.Sequence[RuleId],
        properties: typing.Sequence[PutRulesRequestPropertiesItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RulesResponse]:
        """
        Enable or disable the rules on the policy.

        Parameters
        ----------
        rule_ids : typing.Sequence[RuleId]
            The list of rule IDs for the rules. Set the `rulesIsEnabled` property on these rules.

        properties : typing.Sequence[PutRulesRequestPropertiesItem]
            The list of the `ruleIsEnabled` setting for the rules.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RulesResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "rules",
            method="PUT",
            json={
                "ruleIds": rule_ids,
                "properties": convert_and_respect_annotation_metadata(
                    object_=properties, annotation=typing.Sequence[PutRulesRequestPropertiesItem], direction="write"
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
                    RulesResponse,
                    parse_obj_as(
                        type_=RulesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def get_rule(
        self, rule_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Rule]:
        """
        Get the details about the rule.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rule]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rules/{encode_path_param(rule_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def put_rule(
        self,
        rule_id: int,
        *,
        rule_name: str,
        rule_action: RuleAction,
        rule_priority: int,
        rule_conditions: typing.Sequence[RuleConditionsInner],
        rule_settings: typing.Sequence[RuleSettingsInner],
        rule_description: typing.Optional[str] = OMIT,
        rule_is_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Rule]:
        """
        Update the properties on the rule.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        rule_name : str
            The name of the rule. The name must be unique across all rules for the organization's policy.
            The name can have no more than 256 characters.

        rule_action : RuleAction

        rule_priority : int
            The positive integer that represents the priority of the rule.
            The priority is unique across all rules on the policy for the organization.

        rule_conditions : typing.Sequence[RuleConditionsInner]
            The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.

        rule_settings : typing.Sequence[RuleSettingsInner]
            The list of settings on a rule.

        rule_description : typing.Optional[str]
            The meaningful information about the rule. The description can have no more than 256 characters.

        rule_is_enabled : typing.Optional[bool]
            Specifies whether the rule is enabled.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rule]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rules/{encode_path_param(rule_id)}",
            method="PUT",
            json={
                "ruleName": rule_name,
                "ruleDescription": rule_description,
                "ruleAction": rule_action,
                "rulePriority": rule_priority,
                "ruleIsEnabled": rule_is_enabled,
                "ruleConditions": convert_and_respect_annotation_metadata(
                    object_=rule_conditions, annotation=typing.Sequence[RuleConditionsInner], direction="write"
                ),
                "ruleSettings": convert_and_respect_annotation_metadata(
                    object_=rule_settings, annotation=typing.Sequence[RuleSettingsInner], direction="write"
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
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def delete_rule(
        self, rule_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a rule on the policy for the organization.

        Parameters
        ----------
        rule_id : int
            The ID of the rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rules/{encode_path_param(rule_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def get_regional_locations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Regions]:
        """
        List the regional information for the continents and countries.
        You can use the country code to create a block on the traffic defined in an internet access rule.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Regions]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "geolocations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Regions,
                    parse_obj_as(
                        type_=Regions,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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
