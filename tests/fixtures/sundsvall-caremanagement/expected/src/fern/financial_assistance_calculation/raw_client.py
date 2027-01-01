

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
from ..errors.bad_gateway_error import BadGatewayError
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.calculation_draft import CalculationDraft
from ..types.calculation_response import CalculationResponse
from ..types.problem import Problem
from .types.norm_header_input_norm_type_item import NormHeaderInputNormTypeItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFinancialAssistanceCalculationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def prepare_calculation(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CalculationResponse]:
        """
        Reports whether this month's classified incomes cover every income type the previous calculation had (informationComplete + missingIncomeTypes), records the income warnings on the errand as a single Decision(RECOMMENDATION), and reflects completeness in the errand status (SUPPLEMENT_REQUESTED ⇄ AWAITING_DECISION). Does NOT create a calculation in Lifecare — the financial assistance process calls this each daily loop. Use /commit after a decision to create it in Lifecare.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CalculationResponse]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/calculation/prepare",
            method="POST",
            json={
                "applicant": applicant,
                "coApplicant": co_applicant,
                "applicationMonth": application_month,
                "errandId": errand_id,
                "classifiedIncomes": classified_incomes,
                "unhandledIncomes": unhandled_incomes,
                "changeWarnings": change_warnings,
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
                    CalculationResponse,
                    parse_obj_as(
                        type_=CalculationResponse,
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
            if _response.status_code == 502:
                raise BadGatewayError(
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

    def commit_from_application(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CalculationResponse]:
        """
        Builds the calculation from the data the citizen declared in the application — incomes resolved to FamilyCare types by name, expenses and household from the same feeder the renewal path uses — and creates it in Lifecare FamilyCare in one shot, returning the created calculation id. No SSBTEK, no daily loop, no caseworker draft. Used by the new application process.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CalculationResponse]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/calculation/from-application",
            method="POST",
            json={
                "applicant": applicant,
                "coApplicant": co_applicant,
                "applicationMonth": application_month,
                "errandId": errand_id,
                "classifiedIncomes": classified_incomes,
                "unhandledIncomes": unhandled_incomes,
                "changeWarnings": change_warnings,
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
                    CalculationResponse,
                    parse_obj_as(
                        type_=CalculationResponse,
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
            if _response.status_code == 502:
                raise BadGatewayError(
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

    def commit_calculation(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CalculationResponse]:
        """
        Builds the calculation from the classified incomes and creates it in Lifecare FamilyCare, returning the created calculation id. Called once a decision is taken — never during the daily SSBTEK loop.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CalculationResponse]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/calculation/commit",
            method="POST",
            json={
                "applicant": applicant,
                "coApplicant": co_applicant,
                "applicationMonth": application_month,
                "errandId": errand_id,
                "classifiedIncomes": classified_incomes,
                "unhandledIncomes": unhandled_incomes,
                "changeWarnings": change_warnings,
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
                    CalculationResponse,
                    parse_obj_as(
                        type_=CalculationResponse,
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
            if _response.status_code == 502:
                raise BadGatewayError(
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

    def patch_draft_header(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        norm_id: typing.Optional[int] = OMIT,
        norm_type: typing.Optional[typing.Sequence[NormHeaderInputNormTypeItem]] = OMIT,
        calculation_from_date: typing.Optional[dt.date] = OMIT,
        calculation_to_date: typing.Optional[dt.date] = OMIT,
        calculation_date: typing.Optional[dt.date] = OMIT,
        has_custom_household_size: typing.Optional[bool] = OMIT,
        household_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CalculationDraft]:
        """
        Set the norm, the calculation date window (from/to/date) and the custom household size (common costs). 404 when no draft exists.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        norm_id : typing.Optional[int]
            The selected FamilyCare norm id (Norm)

        norm_type : typing.Optional[typing.Sequence[NormHeaderInputNormTypeItem]]

        calculation_from_date : typing.Optional[dt.date]
            Calculation period start (from)

        calculation_to_date : typing.Optional[dt.date]
            Calculation period end (to)

        calculation_date : typing.Optional[dt.date]
            Calculation date (calculation date)

        has_custom_household_size : typing.Optional[bool]
            Whether a custom household size is used

        household_size : typing.Optional[int]
            The custom household size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CalculationDraft]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/header",
            method="PATCH",
            json={
                "normId": norm_id,
                "normType": norm_type,
                "calculationFromDate": calculation_from_date,
                "calculationToDate": calculation_to_date,
                "calculationDate": calculation_date,
                "hasCustomHouseholdSize": has_custom_household_size,
                "householdSize": household_size,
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
                    CalculationDraft,
                    parse_obj_as(
                        type_=CalculationDraft,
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

    def get_draft(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CalculationDraft]:
        """
        The FamilyCare income rows the financial assistance process prepared (not yet created in Lifecare) for the caseworker to review and edit before a decision. 404 when no draft exists yet.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CalculationDraft]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CalculationDraft,
                    parse_obj_as(
                        type_=CalculationDraft,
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


class AsyncRawFinancialAssistanceCalculationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def prepare_calculation(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CalculationResponse]:
        """
        Reports whether this month's classified incomes cover every income type the previous calculation had (informationComplete + missingIncomeTypes), records the income warnings on the errand as a single Decision(RECOMMENDATION), and reflects completeness in the errand status (SUPPLEMENT_REQUESTED ⇄ AWAITING_DECISION). Does NOT create a calculation in Lifecare — the financial assistance process calls this each daily loop. Use /commit after a decision to create it in Lifecare.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CalculationResponse]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/calculation/prepare",
            method="POST",
            json={
                "applicant": applicant,
                "coApplicant": co_applicant,
                "applicationMonth": application_month,
                "errandId": errand_id,
                "classifiedIncomes": classified_incomes,
                "unhandledIncomes": unhandled_incomes,
                "changeWarnings": change_warnings,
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
                    CalculationResponse,
                    parse_obj_as(
                        type_=CalculationResponse,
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
            if _response.status_code == 502:
                raise BadGatewayError(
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

    async def commit_from_application(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CalculationResponse]:
        """
        Builds the calculation from the data the citizen declared in the application — incomes resolved to FamilyCare types by name, expenses and household from the same feeder the renewal path uses — and creates it in Lifecare FamilyCare in one shot, returning the created calculation id. No SSBTEK, no daily loop, no caseworker draft. Used by the new application process.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CalculationResponse]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/calculation/from-application",
            method="POST",
            json={
                "applicant": applicant,
                "coApplicant": co_applicant,
                "applicationMonth": application_month,
                "errandId": errand_id,
                "classifiedIncomes": classified_incomes,
                "unhandledIncomes": unhandled_incomes,
                "changeWarnings": change_warnings,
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
                    CalculationResponse,
                    parse_obj_as(
                        type_=CalculationResponse,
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
            if _response.status_code == 502:
                raise BadGatewayError(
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

    async def commit_calculation(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CalculationResponse]:
        """
        Builds the calculation from the classified incomes and creates it in Lifecare FamilyCare, returning the created calculation id. Called once a decision is taken — never during the daily SSBTEK loop.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CalculationResponse]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/calculation/commit",
            method="POST",
            json={
                "applicant": applicant,
                "coApplicant": co_applicant,
                "applicationMonth": application_month,
                "errandId": errand_id,
                "classifiedIncomes": classified_incomes,
                "unhandledIncomes": unhandled_incomes,
                "changeWarnings": change_warnings,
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
                    CalculationResponse,
                    parse_obj_as(
                        type_=CalculationResponse,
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
            if _response.status_code == 502:
                raise BadGatewayError(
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

    async def patch_draft_header(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        norm_id: typing.Optional[int] = OMIT,
        norm_type: typing.Optional[typing.Sequence[NormHeaderInputNormTypeItem]] = OMIT,
        calculation_from_date: typing.Optional[dt.date] = OMIT,
        calculation_to_date: typing.Optional[dt.date] = OMIT,
        calculation_date: typing.Optional[dt.date] = OMIT,
        has_custom_household_size: typing.Optional[bool] = OMIT,
        household_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CalculationDraft]:
        """
        Set the norm, the calculation date window (from/to/date) and the custom household size (common costs). 404 when no draft exists.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        norm_id : typing.Optional[int]
            The selected FamilyCare norm id (Norm)

        norm_type : typing.Optional[typing.Sequence[NormHeaderInputNormTypeItem]]

        calculation_from_date : typing.Optional[dt.date]
            Calculation period start (from)

        calculation_to_date : typing.Optional[dt.date]
            Calculation period end (to)

        calculation_date : typing.Optional[dt.date]
            Calculation date (calculation date)

        has_custom_household_size : typing.Optional[bool]
            Whether a custom household size is used

        household_size : typing.Optional[int]
            The custom household size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CalculationDraft]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft/header",
            method="PATCH",
            json={
                "normId": norm_id,
                "normType": norm_type,
                "calculationFromDate": calculation_from_date,
                "calculationToDate": calculation_to_date,
                "calculationDate": calculation_date,
                "hasCustomHouseholdSize": has_custom_household_size,
                "householdSize": household_size,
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
                    CalculationDraft,
                    parse_obj_as(
                        type_=CalculationDraft,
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

    async def get_draft(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CalculationDraft]:
        """
        The FamilyCare income rows the financial assistance process prepared (not yet created in Lifecare) for the caseworker to review and edit before a decision. 404 when no draft exists yet.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CalculationDraft]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/calculation/draft",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CalculationDraft,
                    parse_obj_as(
                        type_=CalculationDraft,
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
