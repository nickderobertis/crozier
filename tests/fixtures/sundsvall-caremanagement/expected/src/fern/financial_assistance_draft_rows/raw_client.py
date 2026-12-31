

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.norm_expense_input_bucket import NormExpenseInputBucket
from ..types.norm_expense_row import NormExpenseRow
from ..types.norm_income_row import NormIncomeRow
from ..types.norm_person_input_role import NormPersonInputRole
from ..types.norm_person_row import NormPersonRow
from ..types.problem import Problem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFinancialAssistanceDraftRowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def add_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        party_id: typing.Optional[str] = OMIT,
        role: typing.Optional[NormPersonInputRole] = OMIT,
        name: typing.Optional[str] = OMIT,
        caseworker_days: typing.Optional[int] = OMIT,
        included: typing.Optional[bool] = OMIT,
        deviation_from_date: typing.Optional[dt.date] = OMIT,
        deviation_to_date: typing.Optional[dt.date] = OMIT,
        norm_interval: typing.Optional[str] = OMIT,
        job_stimulus_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormPersonRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        party_id : typing.Optional[str]
            The party id of the household member

        role : typing.Optional[NormPersonInputRole]
            The role of the household member

        name : typing.Optional[str]
            The name of the household member

        caseworker_days : typing.Optional[int]
            The number of days the caseworker decided

        included : typing.Optional[bool]
            Whether the household member is included in the norm

        deviation_from_date : typing.Optional[dt.date]
            The start date of the member's deviation from the household

        deviation_to_date : typing.Optional[dt.date]
            The end date of the member's deviation from the household

        norm_interval : typing.Optional[str]
            The norm interval applied to the member

        job_stimulus_amount : typing.Optional[float]
            The job stimulus amount applied to the member

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormPersonRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/persons",
            method="POST",
            json={
                "partyId": party_id,
                "role": role,
                "name": name,
                "caseworkerDays": caseworker_days,
                "included": included,
                "deviationFromDate": deviation_from_date,
                "deviationToDate": deviation_to_date,
                "normInterval": norm_interval,
                "jobStimulusAmount": job_stimulus_amount,
                "note": note,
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
                    NormPersonRow,
                    parse_obj_as(
                        type_=NormPersonRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def restore_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormPersonRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormPersonRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/persons/{encode_path_param(row_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormPersonRow,
                    parse_obj_as(
                        type_=NormPersonRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def add_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        type_id: typing.Optional[int] = OMIT,
        type_name: typing.Optional[str] = OMIT,
        applicant_caseworker_amount: typing.Optional[float] = OMIT,
        applicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        coapplicant_caseworker_amount: typing.Optional[float] = OMIT,
        coapplicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormIncomeRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        type_id : typing.Optional[int]
            The FamilyCare income-type id

        type_name : typing.Optional[str]
            The FamilyCare income-type name

        applicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the applicant

        applicant_amount_date : typing.Optional[dt.datetime]
            The date the applicant amount is attributed to

        coapplicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the co-applicant

        coapplicant_amount_date : typing.Optional[dt.datetime]
            The date the co-applicant amount is attributed to

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormIncomeRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/incomes",
            method="POST",
            json={
                "typeId": type_id,
                "typeName": type_name,
                "applicantCaseworkerAmount": applicant_caseworker_amount,
                "applicantAmountDate": applicant_amount_date,
                "coapplicantCaseworkerAmount": coapplicant_caseworker_amount,
                "coapplicantAmountDate": coapplicant_amount_date,
                "note": note,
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
                    NormIncomeRow,
                    parse_obj_as(
                        type_=NormIncomeRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def restore_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormIncomeRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormIncomeRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/incomes/{encode_path_param(row_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormIncomeRow,
                    parse_obj_as(
                        type_=NormIncomeRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def add_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        cost_type: typing.Optional[str] = OMIT,
        bucket: typing.Optional[NormExpenseInputBucket] = OMIT,
        other_sub_type: typing.Optional[str] = OMIT,
        specification: typing.Optional[str] = OMIT,
        applied_amount: typing.Optional[float] = OMIT,
        caseworker_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormExpenseRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        cost_type : typing.Optional[str]
            The cost type

        bucket : typing.Optional[NormExpenseInputBucket]
            Which Lifecare bucket the expense posts to

        other_sub_type : typing.Optional[str]
            The other sub-type (when the cost type is 'other')

        specification : typing.Optional[str]
            The cost specification

        applied_amount : typing.Optional[float]
            The amount applied for (ansökt). Honoured on both create and patch.

        caseworker_amount : typing.Optional[float]
            The amount the caseworker decided

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormExpenseRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/expenses",
            method="POST",
            json={
                "costType": cost_type,
                "bucket": bucket,
                "otherSubType": other_sub_type,
                "specification": specification,
                "appliedAmount": applied_amount,
                "caseworkerAmount": caseworker_amount,
                "note": note,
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
                    NormExpenseRow,
                    parse_obj_as(
                        type_=NormExpenseRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def restore_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormExpenseRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormExpenseRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/expenses/{encode_path_param(row_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormExpenseRow,
                    parse_obj_as(
                        type_=NormExpenseRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def delete_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormPersonRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormPersonRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/persons/{encode_path_param(row_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormPersonRow,
                    parse_obj_as(
                        type_=NormPersonRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def patch_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        party_id: typing.Optional[str] = OMIT,
        role: typing.Optional[NormPersonInputRole] = OMIT,
        name: typing.Optional[str] = OMIT,
        caseworker_days: typing.Optional[int] = OMIT,
        included: typing.Optional[bool] = OMIT,
        deviation_from_date: typing.Optional[dt.date] = OMIT,
        deviation_to_date: typing.Optional[dt.date] = OMIT,
        norm_interval: typing.Optional[str] = OMIT,
        job_stimulus_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormPersonRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        party_id : typing.Optional[str]
            The party id of the household member

        role : typing.Optional[NormPersonInputRole]
            The role of the household member

        name : typing.Optional[str]
            The name of the household member

        caseworker_days : typing.Optional[int]
            The number of days the caseworker decided

        included : typing.Optional[bool]
            Whether the household member is included in the norm

        deviation_from_date : typing.Optional[dt.date]
            The start date of the member's deviation from the household

        deviation_to_date : typing.Optional[dt.date]
            The end date of the member's deviation from the household

        norm_interval : typing.Optional[str]
            The norm interval applied to the member

        job_stimulus_amount : typing.Optional[float]
            The job stimulus amount applied to the member

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormPersonRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/persons/{encode_path_param(row_id)}",
            method="PATCH",
            json={
                "partyId": party_id,
                "role": role,
                "name": name,
                "caseworkerDays": caseworker_days,
                "included": included,
                "deviationFromDate": deviation_from_date,
                "deviationToDate": deviation_to_date,
                "normInterval": norm_interval,
                "jobStimulusAmount": job_stimulus_amount,
                "note": note,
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
                    NormPersonRow,
                    parse_obj_as(
                        type_=NormPersonRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def delete_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormIncomeRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormIncomeRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/incomes/{encode_path_param(row_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormIncomeRow,
                    parse_obj_as(
                        type_=NormIncomeRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def patch_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        type_id: typing.Optional[int] = OMIT,
        type_name: typing.Optional[str] = OMIT,
        applicant_caseworker_amount: typing.Optional[float] = OMIT,
        applicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        coapplicant_caseworker_amount: typing.Optional[float] = OMIT,
        coapplicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormIncomeRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        type_id : typing.Optional[int]
            The FamilyCare income-type id

        type_name : typing.Optional[str]
            The FamilyCare income-type name

        applicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the applicant

        applicant_amount_date : typing.Optional[dt.datetime]
            The date the applicant amount is attributed to

        coapplicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the co-applicant

        coapplicant_amount_date : typing.Optional[dt.datetime]
            The date the co-applicant amount is attributed to

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormIncomeRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/incomes/{encode_path_param(row_id)}",
            method="PATCH",
            json={
                "typeId": type_id,
                "typeName": type_name,
                "applicantCaseworkerAmount": applicant_caseworker_amount,
                "applicantAmountDate": applicant_amount_date,
                "coapplicantCaseworkerAmount": coapplicant_caseworker_amount,
                "coapplicantAmountDate": coapplicant_amount_date,
                "note": note,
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
                    NormIncomeRow,
                    parse_obj_as(
                        type_=NormIncomeRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def delete_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormExpenseRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormExpenseRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/expenses/{encode_path_param(row_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormExpenseRow,
                    parse_obj_as(
                        type_=NormExpenseRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def patch_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        cost_type: typing.Optional[str] = OMIT,
        bucket: typing.Optional[NormExpenseInputBucket] = OMIT,
        other_sub_type: typing.Optional[str] = OMIT,
        specification: typing.Optional[str] = OMIT,
        applied_amount: typing.Optional[float] = OMIT,
        caseworker_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NormExpenseRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        cost_type : typing.Optional[str]
            The cost type

        bucket : typing.Optional[NormExpenseInputBucket]
            Which Lifecare bucket the expense posts to

        other_sub_type : typing.Optional[str]
            The other sub-type (when the cost type is 'other')

        specification : typing.Optional[str]
            The cost specification

        applied_amount : typing.Optional[float]
            The amount applied for (ansökt). Honoured on both create and patch.

        caseworker_amount : typing.Optional[float]
            The amount the caseworker decided

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NormExpenseRow]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/expenses/{encode_path_param(row_id)}",
            method="PATCH",
            json={
                "costType": cost_type,
                "bucket": bucket,
                "otherSubType": other_sub_type,
                "specification": specification,
                "appliedAmount": applied_amount,
                "caseworkerAmount": caseworker_amount,
                "note": note,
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
                    NormExpenseRow,
                    parse_obj_as(
                        type_=NormExpenseRow,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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


class AsyncRawFinancialAssistanceDraftRowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def add_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        party_id: typing.Optional[str] = OMIT,
        role: typing.Optional[NormPersonInputRole] = OMIT,
        name: typing.Optional[str] = OMIT,
        caseworker_days: typing.Optional[int] = OMIT,
        included: typing.Optional[bool] = OMIT,
        deviation_from_date: typing.Optional[dt.date] = OMIT,
        deviation_to_date: typing.Optional[dt.date] = OMIT,
        norm_interval: typing.Optional[str] = OMIT,
        job_stimulus_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormPersonRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        party_id : typing.Optional[str]
            The party id of the household member

        role : typing.Optional[NormPersonInputRole]
            The role of the household member

        name : typing.Optional[str]
            The name of the household member

        caseworker_days : typing.Optional[int]
            The number of days the caseworker decided

        included : typing.Optional[bool]
            Whether the household member is included in the norm

        deviation_from_date : typing.Optional[dt.date]
            The start date of the member's deviation from the household

        deviation_to_date : typing.Optional[dt.date]
            The end date of the member's deviation from the household

        norm_interval : typing.Optional[str]
            The norm interval applied to the member

        job_stimulus_amount : typing.Optional[float]
            The job stimulus amount applied to the member

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormPersonRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/persons",
            method="POST",
            json={
                "partyId": party_id,
                "role": role,
                "name": name,
                "caseworkerDays": caseworker_days,
                "included": included,
                "deviationFromDate": deviation_from_date,
                "deviationToDate": deviation_to_date,
                "normInterval": norm_interval,
                "jobStimulusAmount": job_stimulus_amount,
                "note": note,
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
                    NormPersonRow,
                    parse_obj_as(
                        type_=NormPersonRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def restore_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormPersonRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormPersonRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/persons/{encode_path_param(row_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormPersonRow,
                    parse_obj_as(
                        type_=NormPersonRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def add_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        type_id: typing.Optional[int] = OMIT,
        type_name: typing.Optional[str] = OMIT,
        applicant_caseworker_amount: typing.Optional[float] = OMIT,
        applicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        coapplicant_caseworker_amount: typing.Optional[float] = OMIT,
        coapplicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormIncomeRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        type_id : typing.Optional[int]
            The FamilyCare income-type id

        type_name : typing.Optional[str]
            The FamilyCare income-type name

        applicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the applicant

        applicant_amount_date : typing.Optional[dt.datetime]
            The date the applicant amount is attributed to

        coapplicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the co-applicant

        coapplicant_amount_date : typing.Optional[dt.datetime]
            The date the co-applicant amount is attributed to

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormIncomeRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/incomes",
            method="POST",
            json={
                "typeId": type_id,
                "typeName": type_name,
                "applicantCaseworkerAmount": applicant_caseworker_amount,
                "applicantAmountDate": applicant_amount_date,
                "coapplicantCaseworkerAmount": coapplicant_caseworker_amount,
                "coapplicantAmountDate": coapplicant_amount_date,
                "note": note,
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
                    NormIncomeRow,
                    parse_obj_as(
                        type_=NormIncomeRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def restore_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormIncomeRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormIncomeRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/incomes/{encode_path_param(row_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormIncomeRow,
                    parse_obj_as(
                        type_=NormIncomeRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def add_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        cost_type: typing.Optional[str] = OMIT,
        bucket: typing.Optional[NormExpenseInputBucket] = OMIT,
        other_sub_type: typing.Optional[str] = OMIT,
        specification: typing.Optional[str] = OMIT,
        applied_amount: typing.Optional[float] = OMIT,
        caseworker_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormExpenseRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        cost_type : typing.Optional[str]
            The cost type

        bucket : typing.Optional[NormExpenseInputBucket]
            Which Lifecare bucket the expense posts to

        other_sub_type : typing.Optional[str]
            The other sub-type (when the cost type is 'other')

        specification : typing.Optional[str]
            The cost specification

        applied_amount : typing.Optional[float]
            The amount applied for (ansökt). Honoured on both create and patch.

        caseworker_amount : typing.Optional[float]
            The amount the caseworker decided

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormExpenseRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/expenses",
            method="POST",
            json={
                "costType": cost_type,
                "bucket": bucket,
                "otherSubType": other_sub_type,
                "specification": specification,
                "appliedAmount": applied_amount,
                "caseworkerAmount": caseworker_amount,
                "note": note,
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
                    NormExpenseRow,
                    parse_obj_as(
                        type_=NormExpenseRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def restore_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormExpenseRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormExpenseRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/expenses/{encode_path_param(row_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormExpenseRow,
                    parse_obj_as(
                        type_=NormExpenseRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def delete_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormPersonRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormPersonRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/persons/{encode_path_param(row_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormPersonRow,
                    parse_obj_as(
                        type_=NormPersonRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def patch_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        party_id: typing.Optional[str] = OMIT,
        role: typing.Optional[NormPersonInputRole] = OMIT,
        name: typing.Optional[str] = OMIT,
        caseworker_days: typing.Optional[int] = OMIT,
        included: typing.Optional[bool] = OMIT,
        deviation_from_date: typing.Optional[dt.date] = OMIT,
        deviation_to_date: typing.Optional[dt.date] = OMIT,
        norm_interval: typing.Optional[str] = OMIT,
        job_stimulus_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormPersonRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        party_id : typing.Optional[str]
            The party id of the household member

        role : typing.Optional[NormPersonInputRole]
            The role of the household member

        name : typing.Optional[str]
            The name of the household member

        caseworker_days : typing.Optional[int]
            The number of days the caseworker decided

        included : typing.Optional[bool]
            Whether the household member is included in the norm

        deviation_from_date : typing.Optional[dt.date]
            The start date of the member's deviation from the household

        deviation_to_date : typing.Optional[dt.date]
            The end date of the member's deviation from the household

        norm_interval : typing.Optional[str]
            The norm interval applied to the member

        job_stimulus_amount : typing.Optional[float]
            The job stimulus amount applied to the member

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormPersonRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/persons/{encode_path_param(row_id)}",
            method="PATCH",
            json={
                "partyId": party_id,
                "role": role,
                "name": name,
                "caseworkerDays": caseworker_days,
                "included": included,
                "deviationFromDate": deviation_from_date,
                "deviationToDate": deviation_to_date,
                "normInterval": norm_interval,
                "jobStimulusAmount": job_stimulus_amount,
                "note": note,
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
                    NormPersonRow,
                    parse_obj_as(
                        type_=NormPersonRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def delete_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormIncomeRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormIncomeRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/incomes/{encode_path_param(row_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormIncomeRow,
                    parse_obj_as(
                        type_=NormIncomeRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def patch_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        type_id: typing.Optional[int] = OMIT,
        type_name: typing.Optional[str] = OMIT,
        applicant_caseworker_amount: typing.Optional[float] = OMIT,
        applicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        coapplicant_caseworker_amount: typing.Optional[float] = OMIT,
        coapplicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormIncomeRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        type_id : typing.Optional[int]
            The FamilyCare income-type id

        type_name : typing.Optional[str]
            The FamilyCare income-type name

        applicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the applicant

        applicant_amount_date : typing.Optional[dt.datetime]
            The date the applicant amount is attributed to

        coapplicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the co-applicant

        coapplicant_amount_date : typing.Optional[dt.datetime]
            The date the co-applicant amount is attributed to

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormIncomeRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/incomes/{encode_path_param(row_id)}",
            method="PATCH",
            json={
                "typeId": type_id,
                "typeName": type_name,
                "applicantCaseworkerAmount": applicant_caseworker_amount,
                "applicantAmountDate": applicant_amount_date,
                "coapplicantCaseworkerAmount": coapplicant_caseworker_amount,
                "coapplicantAmountDate": coapplicant_amount_date,
                "note": note,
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
                    NormIncomeRow,
                    parse_obj_as(
                        type_=NormIncomeRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def delete_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormExpenseRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormExpenseRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/expenses/{encode_path_param(row_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NormExpenseRow,
                    parse_obj_as(
                        type_=NormExpenseRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def patch_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        cost_type: typing.Optional[str] = OMIT,
        bucket: typing.Optional[NormExpenseInputBucket] = OMIT,
        other_sub_type: typing.Optional[str] = OMIT,
        specification: typing.Optional[str] = OMIT,
        applied_amount: typing.Optional[float] = OMIT,
        caseworker_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NormExpenseRow]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        cost_type : typing.Optional[str]
            The cost type

        bucket : typing.Optional[NormExpenseInputBucket]
            Which Lifecare bucket the expense posts to

        other_sub_type : typing.Optional[str]
            The other sub-type (when the cost type is 'other')

        specification : typing.Optional[str]
            The cost specification

        applied_amount : typing.Optional[float]
            The amount applied for (ansökt). Honoured on both create and patch.

        caseworker_amount : typing.Optional[float]
            The amount the caseworker decided

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NormExpenseRow]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/expenses/{encode_path_param(row_id)}",
            method="PATCH",
            json={
                "costType": cost_type,
                "bucket": bucket,
                "otherSubType": other_sub_type,
                "specification": specification,
                "appliedAmount": applied_amount,
                "caseworkerAmount": caseworker_amount,
                "note": note,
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
                    NormExpenseRow,
                    parse_obj_as(
                        type_=NormExpenseRow,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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
