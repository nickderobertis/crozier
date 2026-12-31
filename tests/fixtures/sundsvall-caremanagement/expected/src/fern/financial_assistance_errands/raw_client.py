

import datetime as dt
import json
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param, jsonable_encoder
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.asset import Asset
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.child import Child
from ..types.cost import Cost
from ..types.create_financial_assistance_request import CreateFinancialAssistanceRequest
from ..types.financial_assistance_data_application_type import FinancialAssistanceDataApplicationType
from ..types.financial_assistance_data_housing_form import FinancialAssistanceDataHousingForm
from ..types.financial_assistance_data_marital_status import FinancialAssistanceDataMaritalStatus
from ..types.financial_assistance_data_norm_type_item import FinancialAssistanceDataNormTypeItem
from ..types.financial_assistance_data_period_choice import FinancialAssistanceDataPeriodChoice
from ..types.financial_assistance_view import FinancialAssistanceView
from ..types.form_snapshot import FormSnapshot
from ..types.income import Income
from ..types.job_application import JobApplication
from ..types.pending_benefit import PendingBenefit
from ..types.person import Person
from ..types.planned_activity import PlannedActivity
from ..types.planning import Planning
from ..types.problem import Problem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFinancialAssistanceErrandsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_errand1(
        self,
        municipality_id: str,
        namespace: str,
        type_slug: str,
        *,
        request: CreateFinancialAssistanceRequest,
        attachments: typing.Optional[typing.List[core.File]] = OMIT,
        case_data: typing.Optional[core.File] = OMIT,
        form_snapshot: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Multipart request. The 'request' part carries the application (JSON); the optional 'attachments' part carries the citizen's supporting files (any type); the optional 'caseData' part carries the application snapshot (case data), stored as a single CASE_DATA attachment renamed to {errandNumber}.pdf; the optional 'formSnapshot' part carries the self-describing JSON snapshot of the form exactly as the applicant saw it (every question, help/info/notice text, option label and answer), captured write-once for the legal record and readable back via GET .../form-snapshot. typeSlug is one of financial-assistance-new, financial-assistance-renewal, financial-assistance-supplementary. Each attachment is stored on the errand, and a single combined PDF merging them all is generated and stored alongside.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        type_slug : str

        request : CreateFinancialAssistanceRequest

        attachments : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        case_data : typing.Optional[core.File]
            See core.File for more documentation

        form_snapshot : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(type_slug)}",
            method="POST",
            data={
                "request": json.dumps(jsonable_encoder(request)),
                "formSnapshot": form_snapshot,
            },
            files={
                **({"attachments": attachments} if attachments is not None else {}),
                **({"caseData": case_data} if case_data is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_data(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        application_type: typing.Optional[FinancialAssistanceDataApplicationType] = OMIT,
        marital_status: typing.Optional[FinancialAssistanceDataMaritalStatus] = OMIT,
        period_month: typing.Optional[int] = OMIT,
        period_year: typing.Optional[int] = OMIT,
        period_choice: typing.Optional[FinancialAssistanceDataPeriodChoice] = OMIT,
        norm_type: typing.Optional[typing.Sequence[FinancialAssistanceDataNormTypeItem]] = OMIT,
        other_benefit_description: typing.Optional[str] = OMIT,
        livelihood_description: typing.Optional[str] = OMIT,
        has_children_under21: typing.Optional[bool] = OMIT,
        children_residence_changed: typing.Optional[bool] = OMIT,
        children_residence_change_description: typing.Optional[str] = OMIT,
        housing_form: typing.Optional[FinancialAssistanceDataHousingForm] = OMIT,
        housing_person_count: typing.Optional[int] = OMIT,
        housing_rooms_plus_kitchen: typing.Optional[int] = OMIT,
        housing_description: typing.Optional[str] = OMIT,
        housing_changed: typing.Optional[bool] = OMIT,
        housing_change_description: typing.Optional[str] = OMIT,
        has_incomes: typing.Optional[bool] = OMIT,
        has_pending_benefits: typing.Optional[bool] = OMIT,
        has_assets: typing.Optional[bool] = OMIT,
        stays_in_municipality: typing.Optional[bool] = OMIT,
        stay_description: typing.Optional[str] = OMIT,
        attestation: typing.Optional[bool] = OMIT,
        attested_at: typing.Optional[dt.datetime] = OMIT,
        children: typing.Optional[typing.Sequence[Child]] = OMIT,
        costs: typing.Optional[typing.Sequence[Cost]] = OMIT,
        incomes: typing.Optional[typing.Sequence[Income]] = OMIT,
        pending_benefits: typing.Optional[typing.Sequence[PendingBenefit]] = OMIT,
        assets: typing.Optional[typing.Sequence[Asset]] = OMIT,
        persons: typing.Optional[typing.Sequence[Person]] = OMIT,
        plannings: typing.Optional[typing.Sequence[Planning]] = OMIT,
        planned_activities: typing.Optional[typing.Sequence[PlannedActivity]] = OMIT,
        job_applications: typing.Optional[typing.Sequence[JobApplication]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        PATCH semantics: non-null fields replace the stored values, null fields are left untouched. Server-owned fields (applicationType, lastDailyRunAt, timestamps) are never written from client data.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        application_type : typing.Optional[FinancialAssistanceDataApplicationType]
            The type of application

        marital_status : typing.Optional[FinancialAssistanceDataMaritalStatus]
            Marital status of the applicant

        period_month : typing.Optional[int]
            The month the application period concerns

        period_year : typing.Optional[int]
            The year the application period concerns

        period_choice : typing.Optional[FinancialAssistanceDataPeriodChoice]
            Choice of application period

        norm_type : typing.Optional[typing.Sequence[FinancialAssistanceDataNormTypeItem]]

        other_benefit_description : typing.Optional[str]
            Description of the other benefit

        livelihood_description : typing.Optional[str]
            Description of the applicant's livelihood

        has_children_under21 : typing.Optional[bool]
            Whether the household has children under 21

        children_residence_changed : typing.Optional[bool]
            Whether the children's residence situation has changed

        children_residence_change_description : typing.Optional[str]
            Description of the change in children's residence

        housing_form : typing.Optional[FinancialAssistanceDataHousingForm]
            The household's housing form

        housing_person_count : typing.Optional[int]
            Total number of persons (adults and children) living in the housing

        housing_rooms_plus_kitchen : typing.Optional[int]
            Number of rooms plus kitchen

        housing_description : typing.Optional[str]
            Free text description of the housing

        housing_changed : typing.Optional[bool]
            Whether the housing situation has changed

        housing_change_description : typing.Optional[str]
            Description of the housing change

        has_incomes : typing.Optional[bool]
            Whether the household has incomes

        has_pending_benefits : typing.Optional[bool]
            Whether the household has pending benefits

        has_assets : typing.Optional[bool]
            Whether the household has assets

        stays_in_municipality : typing.Optional[bool]
            Whether the applicant stays in the municipality

        stay_description : typing.Optional[str]
            Description of the applicant's stay

        attestation : typing.Optional[bool]
            Whether the applicant has attested the application

        attested_at : typing.Optional[dt.datetime]
            When the application was attested

        children : typing.Optional[typing.Sequence[Child]]
            Children included in the application

        costs : typing.Optional[typing.Sequence[Cost]]
            Costs applied for

        incomes : typing.Optional[typing.Sequence[Income]]
            Incomes reported

        pending_benefits : typing.Optional[typing.Sequence[PendingBenefit]]
            Pending benefits

        assets : typing.Optional[typing.Sequence[Asset]]
            Assets owned

        persons : typing.Optional[typing.Sequence[Person]]
            Persons on the application

        plannings : typing.Optional[typing.Sequence[Planning]]
            Plannings towards self-sufficiency

        planned_activities : typing.Optional[typing.Sequence[PlannedActivity]]
            Planned activities

        job_applications : typing.Optional[typing.Sequence[JobApplication]]
            Job applications

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/data",
            method="PATCH",
            json={
                "applicationType": application_type,
                "maritalStatus": marital_status,
                "periodMonth": period_month,
                "periodYear": period_year,
                "periodChoice": period_choice,
                "normType": norm_type,
                "otherBenefitDescription": other_benefit_description,
                "livelihoodDescription": livelihood_description,
                "hasChildrenUnder21": has_children_under21,
                "childrenResidenceChanged": children_residence_changed,
                "childrenResidenceChangeDescription": children_residence_change_description,
                "housingForm": housing_form,
                "housingPersonCount": housing_person_count,
                "housingRoomsPlusKitchen": housing_rooms_plus_kitchen,
                "housingDescription": housing_description,
                "housingChanged": housing_changed,
                "housingChangeDescription": housing_change_description,
                "hasIncomes": has_incomes,
                "hasPendingBenefits": has_pending_benefits,
                "hasAssets": has_assets,
                "staysInMunicipality": stays_in_municipality,
                "stayDescription": stay_description,
                "attestation": attestation,
                "attestedAt": attested_at,
                "children": convert_and_respect_annotation_metadata(
                    object_=children, annotation=typing.Sequence[Child], direction="write"
                ),
                "costs": convert_and_respect_annotation_metadata(
                    object_=costs, annotation=typing.Sequence[Cost], direction="write"
                ),
                "incomes": convert_and_respect_annotation_metadata(
                    object_=incomes, annotation=typing.Sequence[Income], direction="write"
                ),
                "pendingBenefits": convert_and_respect_annotation_metadata(
                    object_=pending_benefits, annotation=typing.Sequence[PendingBenefit], direction="write"
                ),
                "assets": convert_and_respect_annotation_metadata(
                    object_=assets, annotation=typing.Sequence[Asset], direction="write"
                ),
                "persons": convert_and_respect_annotation_metadata(
                    object_=persons, annotation=typing.Sequence[Person], direction="write"
                ),
                "plannings": convert_and_respect_annotation_metadata(
                    object_=plannings, annotation=typing.Sequence[Planning], direction="write"
                ),
                "plannedActivities": convert_and_respect_annotation_metadata(
                    object_=planned_activities, annotation=typing.Sequence[PlannedActivity], direction="write"
                ),
                "jobApplications": convert_and_respect_annotation_metadata(
                    object_=job_applications, annotation=typing.Sequence[JobApplication], direction="write"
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
                return HttpResponse(response=_response, data=None)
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

    def read_errand1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FinancialAssistanceView]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FinancialAssistanceView]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FinancialAssistanceView,
                    parse_obj_as(
                        type_=FinancialAssistanceView,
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

    def read_form_snapshot(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FormSnapshot]:
        """
        The immutable, self-describing snapshot of the citizen-facing application form exactly as the applicant saw and answered it — every section, question label, help/info/notice text, option label and answer — captured at submission for the legal record. A generic renderer can walk it without the frontend that produced it. 404 when no snapshot was captured for the errand.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FormSnapshot]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/form-snapshot",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FormSnapshot,
                    parse_obj_as(
                        type_=FormSnapshot,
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


class AsyncRawFinancialAssistanceErrandsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_errand1(
        self,
        municipality_id: str,
        namespace: str,
        type_slug: str,
        *,
        request: CreateFinancialAssistanceRequest,
        attachments: typing.Optional[typing.List[core.File]] = OMIT,
        case_data: typing.Optional[core.File] = OMIT,
        form_snapshot: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Multipart request. The 'request' part carries the application (JSON); the optional 'attachments' part carries the citizen's supporting files (any type); the optional 'caseData' part carries the application snapshot (case data), stored as a single CASE_DATA attachment renamed to {errandNumber}.pdf; the optional 'formSnapshot' part carries the self-describing JSON snapshot of the form exactly as the applicant saw it (every question, help/info/notice text, option label and answer), captured write-once for the legal record and readable back via GET .../form-snapshot. typeSlug is one of financial-assistance-new, financial-assistance-renewal, financial-assistance-supplementary. Each attachment is stored on the errand, and a single combined PDF merging them all is generated and stored alongside.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        type_slug : str

        request : CreateFinancialAssistanceRequest

        attachments : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        case_data : typing.Optional[core.File]
            See core.File for more documentation

        form_snapshot : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(type_slug)}",
            method="POST",
            data={
                "request": json.dumps(jsonable_encoder(request)),
                "formSnapshot": form_snapshot,
            },
            files={
                **({"attachments": attachments} if attachments is not None else {}),
                **({"caseData": case_data} if case_data is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_data(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        application_type: typing.Optional[FinancialAssistanceDataApplicationType] = OMIT,
        marital_status: typing.Optional[FinancialAssistanceDataMaritalStatus] = OMIT,
        period_month: typing.Optional[int] = OMIT,
        period_year: typing.Optional[int] = OMIT,
        period_choice: typing.Optional[FinancialAssistanceDataPeriodChoice] = OMIT,
        norm_type: typing.Optional[typing.Sequence[FinancialAssistanceDataNormTypeItem]] = OMIT,
        other_benefit_description: typing.Optional[str] = OMIT,
        livelihood_description: typing.Optional[str] = OMIT,
        has_children_under21: typing.Optional[bool] = OMIT,
        children_residence_changed: typing.Optional[bool] = OMIT,
        children_residence_change_description: typing.Optional[str] = OMIT,
        housing_form: typing.Optional[FinancialAssistanceDataHousingForm] = OMIT,
        housing_person_count: typing.Optional[int] = OMIT,
        housing_rooms_plus_kitchen: typing.Optional[int] = OMIT,
        housing_description: typing.Optional[str] = OMIT,
        housing_changed: typing.Optional[bool] = OMIT,
        housing_change_description: typing.Optional[str] = OMIT,
        has_incomes: typing.Optional[bool] = OMIT,
        has_pending_benefits: typing.Optional[bool] = OMIT,
        has_assets: typing.Optional[bool] = OMIT,
        stays_in_municipality: typing.Optional[bool] = OMIT,
        stay_description: typing.Optional[str] = OMIT,
        attestation: typing.Optional[bool] = OMIT,
        attested_at: typing.Optional[dt.datetime] = OMIT,
        children: typing.Optional[typing.Sequence[Child]] = OMIT,
        costs: typing.Optional[typing.Sequence[Cost]] = OMIT,
        incomes: typing.Optional[typing.Sequence[Income]] = OMIT,
        pending_benefits: typing.Optional[typing.Sequence[PendingBenefit]] = OMIT,
        assets: typing.Optional[typing.Sequence[Asset]] = OMIT,
        persons: typing.Optional[typing.Sequence[Person]] = OMIT,
        plannings: typing.Optional[typing.Sequence[Planning]] = OMIT,
        planned_activities: typing.Optional[typing.Sequence[PlannedActivity]] = OMIT,
        job_applications: typing.Optional[typing.Sequence[JobApplication]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        PATCH semantics: non-null fields replace the stored values, null fields are left untouched. Server-owned fields (applicationType, lastDailyRunAt, timestamps) are never written from client data.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        application_type : typing.Optional[FinancialAssistanceDataApplicationType]
            The type of application

        marital_status : typing.Optional[FinancialAssistanceDataMaritalStatus]
            Marital status of the applicant

        period_month : typing.Optional[int]
            The month the application period concerns

        period_year : typing.Optional[int]
            The year the application period concerns

        period_choice : typing.Optional[FinancialAssistanceDataPeriodChoice]
            Choice of application period

        norm_type : typing.Optional[typing.Sequence[FinancialAssistanceDataNormTypeItem]]

        other_benefit_description : typing.Optional[str]
            Description of the other benefit

        livelihood_description : typing.Optional[str]
            Description of the applicant's livelihood

        has_children_under21 : typing.Optional[bool]
            Whether the household has children under 21

        children_residence_changed : typing.Optional[bool]
            Whether the children's residence situation has changed

        children_residence_change_description : typing.Optional[str]
            Description of the change in children's residence

        housing_form : typing.Optional[FinancialAssistanceDataHousingForm]
            The household's housing form

        housing_person_count : typing.Optional[int]
            Total number of persons (adults and children) living in the housing

        housing_rooms_plus_kitchen : typing.Optional[int]
            Number of rooms plus kitchen

        housing_description : typing.Optional[str]
            Free text description of the housing

        housing_changed : typing.Optional[bool]
            Whether the housing situation has changed

        housing_change_description : typing.Optional[str]
            Description of the housing change

        has_incomes : typing.Optional[bool]
            Whether the household has incomes

        has_pending_benefits : typing.Optional[bool]
            Whether the household has pending benefits

        has_assets : typing.Optional[bool]
            Whether the household has assets

        stays_in_municipality : typing.Optional[bool]
            Whether the applicant stays in the municipality

        stay_description : typing.Optional[str]
            Description of the applicant's stay

        attestation : typing.Optional[bool]
            Whether the applicant has attested the application

        attested_at : typing.Optional[dt.datetime]
            When the application was attested

        children : typing.Optional[typing.Sequence[Child]]
            Children included in the application

        costs : typing.Optional[typing.Sequence[Cost]]
            Costs applied for

        incomes : typing.Optional[typing.Sequence[Income]]
            Incomes reported

        pending_benefits : typing.Optional[typing.Sequence[PendingBenefit]]
            Pending benefits

        assets : typing.Optional[typing.Sequence[Asset]]
            Assets owned

        persons : typing.Optional[typing.Sequence[Person]]
            Persons on the application

        plannings : typing.Optional[typing.Sequence[Planning]]
            Plannings towards self-sufficiency

        planned_activities : typing.Optional[typing.Sequence[PlannedActivity]]
            Planned activities

        job_applications : typing.Optional[typing.Sequence[JobApplication]]
            Job applications

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/data",
            method="PATCH",
            json={
                "applicationType": application_type,
                "maritalStatus": marital_status,
                "periodMonth": period_month,
                "periodYear": period_year,
                "periodChoice": period_choice,
                "normType": norm_type,
                "otherBenefitDescription": other_benefit_description,
                "livelihoodDescription": livelihood_description,
                "hasChildrenUnder21": has_children_under21,
                "childrenResidenceChanged": children_residence_changed,
                "childrenResidenceChangeDescription": children_residence_change_description,
                "housingForm": housing_form,
                "housingPersonCount": housing_person_count,
                "housingRoomsPlusKitchen": housing_rooms_plus_kitchen,
                "housingDescription": housing_description,
                "housingChanged": housing_changed,
                "housingChangeDescription": housing_change_description,
                "hasIncomes": has_incomes,
                "hasPendingBenefits": has_pending_benefits,
                "hasAssets": has_assets,
                "staysInMunicipality": stays_in_municipality,
                "stayDescription": stay_description,
                "attestation": attestation,
                "attestedAt": attested_at,
                "children": convert_and_respect_annotation_metadata(
                    object_=children, annotation=typing.Sequence[Child], direction="write"
                ),
                "costs": convert_and_respect_annotation_metadata(
                    object_=costs, annotation=typing.Sequence[Cost], direction="write"
                ),
                "incomes": convert_and_respect_annotation_metadata(
                    object_=incomes, annotation=typing.Sequence[Income], direction="write"
                ),
                "pendingBenefits": convert_and_respect_annotation_metadata(
                    object_=pending_benefits, annotation=typing.Sequence[PendingBenefit], direction="write"
                ),
                "assets": convert_and_respect_annotation_metadata(
                    object_=assets, annotation=typing.Sequence[Asset], direction="write"
                ),
                "persons": convert_and_respect_annotation_metadata(
                    object_=persons, annotation=typing.Sequence[Person], direction="write"
                ),
                "plannings": convert_and_respect_annotation_metadata(
                    object_=plannings, annotation=typing.Sequence[Planning], direction="write"
                ),
                "plannedActivities": convert_and_respect_annotation_metadata(
                    object_=planned_activities, annotation=typing.Sequence[PlannedActivity], direction="write"
                ),
                "jobApplications": convert_and_respect_annotation_metadata(
                    object_=job_applications, annotation=typing.Sequence[JobApplication], direction="write"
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
                return AsyncHttpResponse(response=_response, data=None)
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

    async def read_errand1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FinancialAssistanceView]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FinancialAssistanceView]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FinancialAssistanceView,
                    parse_obj_as(
                        type_=FinancialAssistanceView,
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

    async def read_form_snapshot(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FormSnapshot]:
        """
        The immutable, self-describing snapshot of the citizen-facing application form exactly as the applicant saw and answered it — every section, question label, help/info/notice text, option label and answer — captured at submission for the legal record. A generic renderer can walk it without the frontend that produced it. 404 when no snapshot was captured for the errand.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FormSnapshot]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/{encode_path_param(errand_id)}/form-snapshot",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FormSnapshot,
                    parse_obj_as(
                        type_=FormSnapshot,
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
