

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..types.ae_consent_status import AeConsentStatus
from ..types.augment_consent_response import AugmentConsentResponse
from ..types.authorization_details import AuthorizationDetails
from ..types.cbuae_consent_body import CbuaeConsentBody
from ..types.consent_validate_response import ConsentValidateResponse
from ..types.error import Error
from ..types.new_consent_authorization_channel import NewConsentAuthorizationChannel
from ..types.psu_identifiers import PsuIdentifiers
from ..types.tpp import Tpp
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawConsentActionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def augment_account_consent(
        self,
        *,
        id: str,
        consent_type: str,
        request: AuthorizationDetails,
        request_headers: typing.Dict[str, typing.Any],
        tpp: Tpp,
        consent_group_id: typing.Optional[str] = OMIT,
        request_url: typing.Optional[str] = OMIT,
        status: typing.Optional[AeConsentStatus] = OMIT,
        consent_body: typing.Optional[CbuaeConsentBody] = OMIT,
        authorization_channel: typing.Optional[NewConsentAuthorizationChannel] = OMIT,
        interaction_id: typing.Optional[str] = OMIT,
        ozone_supplementary_information: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        updated_at: typing.Optional[float] = OMIT,
        par_id: typing.Optional[str] = OMIT,
        rar_type: typing.Optional[str] = OMIT,
        standard_version: typing.Optional[str] = OMIT,
        psu_identifiers: typing.Optional[PsuIdentifiers] = OMIT,
        account_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        supplementary_information: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        payment_context: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        connect_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AugmentConsentResponse]:
        """
        The API is called by Ozone to allow a Financial Institution to augment additional information that may apply to the account consent

        The request body contains the entire consent record as stored in the Consent Manager.

        Parameters
        ----------
        id : str
            A unique identifier for the consent in uuid-v4 format.

        consent_type : str
            The type of the consent that is being created.

            Each financial institution's instance may support a different set of consent types
            The Consent Manager supports the creation of consents of different consent types depending on the standards supported.

            - cbuae-account-access-consents
            - cbuae-service-initiation-consents
            - cbuae-insurance-consents

        request : AuthorizationDetails

        request_headers : typing.Dict[str, typing.Any]
            The entire set of Http request headers that was received by Ozone from the TPP

        tpp : Tpp

        consent_group_id : typing.Optional[str]
            A unique identifier for the consent group in uuid-v4 format.
            The consent group id is used to group together consents that are related to each other.

        request_url : typing.Optional[str]
            The request url of Http request that was received by Ozone from the TPP

        status : typing.Optional[AeConsentStatus]

        consent_body : typing.Optional[CbuaeConsentBody]

        authorization_channel : typing.Optional[NewConsentAuthorizationChannel]

        interaction_id : typing.Optional[str]
            The heimdall interaction id that this consent is associated with.

        ozone_supplementary_information : typing.Optional[typing.Dict[str, typing.Any]]

        updated_at : typing.Optional[float]

        par_id : typing.Optional[str]
            A unique identifier for the PAR request that created this consent.
            The value matches the value of the request_uri returned by the post call to the PAR endpoint.

        rar_type : typing.Optional[str]
            The authorization detail type of the RAR request that resulted in this consent.
            This value matches the Type of the authorization_details element of the RAR request.
            Its value will be one of the authorization_details_types_supported on the well-known endpoint.

        standard_version : typing.Optional[str]
            The standardVersion field specifies the standardized version of an API set. An API set refers to a group of APIs designed to deliver a specific functionality (e.g., accounts, payments, insurance). Example values: 'v1.0', 'v2.1', or 'insurance:v1.1'."

        psu_identifiers : typing.Optional[PsuIdentifiers]

        account_ids : typing.Optional[typing.Sequence[str]]
            An array of account ids associated with the consent. The array must be populated once consent has been authorised.
            For payment consents, the array must always have one element - the debtor account from which the payment will be made
            For CBPII consents, the array must always have one element - the account for which CoF requests will be answered
            For AIS requests, the array may contain multiple values, representing each of the payment accounts for which an AIS service will be provided.

        supplementary_information : typing.Optional[typing.Dict[str, typing.Any]]
            Contains additional information at the discretion of the financial institution.

        payment_context : typing.Optional[typing.Dict[str, typing.Any]]

        connect_token : typing.Optional[str]
            A bearer token that will be sent as the `Authorization` header for calls to Ozone Connect made under this consent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AugmentConsentResponse]
            Indicates a successful operation

            The response consists of fields that must be augmented into the consent.

            These fields will be different for each consent type.
        """
        _response = self._client_wrapper.httpx_client.request(
            "consent/action/augment",
            method="POST",
            json={
                "id": id,
                "consentGroupId": consent_group_id,
                "requestUrl": request_url,
                "consentType": consent_type,
                "status": status,
                "request": convert_and_respect_annotation_metadata(
                    object_=request, annotation=AuthorizationDetails, direction="write"
                ),
                "requestHeaders": request_headers,
                "consentBody": convert_and_respect_annotation_metadata(
                    object_=consent_body, annotation=CbuaeConsentBody, direction="write"
                ),
                "authorizationChannel": authorization_channel,
                "interactionId": interaction_id,
                "tpp": convert_and_respect_annotation_metadata(object_=tpp, annotation=Tpp, direction="write"),
                "ozoneSupplementaryInformation": ozone_supplementary_information,
                "updatedAt": updated_at,
                "parId": par_id,
                "rarType": rar_type,
                "standardVersion": standard_version,
                "psuIdentifiers": convert_and_respect_annotation_metadata(
                    object_=psu_identifiers, annotation=PsuIdentifiers, direction="write"
                ),
                "accountIds": account_ids,
                "supplementaryInformation": supplementary_information,
                "paymentContext": payment_context,
                "ConnectToken": connect_token,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AugmentConsentResponse,
                    parse_obj_as(
                        type_=AugmentConsentResponse,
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

    def validate_consent(
        self,
        *,
        id: str,
        consent_type: str,
        request: AuthorizationDetails,
        request_headers: typing.Dict[str, typing.Any],
        tpp: Tpp,
        consent_group_id: typing.Optional[str] = OMIT,
        request_url: typing.Optional[str] = OMIT,
        status: typing.Optional[AeConsentStatus] = OMIT,
        consent_body: typing.Optional[CbuaeConsentBody] = OMIT,
        authorization_channel: typing.Optional[NewConsentAuthorizationChannel] = OMIT,
        interaction_id: typing.Optional[str] = OMIT,
        ozone_supplementary_information: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        updated_at: typing.Optional[float] = OMIT,
        par_id: typing.Optional[str] = OMIT,
        rar_type: typing.Optional[str] = OMIT,
        standard_version: typing.Optional[str] = OMIT,
        psu_identifiers: typing.Optional[PsuIdentifiers] = OMIT,
        account_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        supplementary_information: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        payment_context: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        connect_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ConsentValidateResponse]:
        """
        The API is called by Ozone to allow a financial institution to carry out additional validations before a consent is created.

        The request body contains the entire consent along with contextual information.

        Typically this could be used for situations like:
        - soft validation of the debtor account (e.g. to ensure that it is a debtor account managed by the financial institution)
        - populating charges and exchange rate information

        Note that a financial institution only need to implement this API where it needs to correlate information in the consent payload
        with data held in its systems. If this is not the case, "local" validations can be configured in Ozone that do not require a remote call.

        The financial institution must return a response that includes a status. If the status is set to `valid`, the consent is saved and processing continues.

        If the status is set to `invalid` the processing fails and an error response is sent to the TPP.

        Parameters
        ----------
        id : str
            A unique identifier for the consent in uuid-v4 format.

        consent_type : str
            The type of the consent that is being created.

            Each financial institution's instance may support a different set of consent types
            The Consent Manager supports the creation of consents of different consent types depending on the standards supported.

            - cbuae-account-access-consents
            - cbuae-service-initiation-consents
            - cbuae-insurance-consents

        request : AuthorizationDetails

        request_headers : typing.Dict[str, typing.Any]
            The entire set of Http request headers that was received by Ozone from the TPP

        tpp : Tpp

        consent_group_id : typing.Optional[str]
            A unique identifier for the consent group in uuid-v4 format.
            The consent group id is used to group together consents that are related to each other.

        request_url : typing.Optional[str]
            The request url of Http request that was received by Ozone from the TPP

        status : typing.Optional[AeConsentStatus]

        consent_body : typing.Optional[CbuaeConsentBody]

        authorization_channel : typing.Optional[NewConsentAuthorizationChannel]

        interaction_id : typing.Optional[str]
            The heimdall interaction id that this consent is associated with.

        ozone_supplementary_information : typing.Optional[typing.Dict[str, typing.Any]]

        updated_at : typing.Optional[float]

        par_id : typing.Optional[str]
            A unique identifier for the PAR request that created this consent.
            The value matches the value of the request_uri returned by the post call to the PAR endpoint.

        rar_type : typing.Optional[str]
            The authorization detail type of the RAR request that resulted in this consent.
            This value matches the Type of the authorization_details element of the RAR request.
            Its value will be one of the authorization_details_types_supported on the well-known endpoint.

        standard_version : typing.Optional[str]
            The standardVersion field specifies the standardized version of an API set. An API set refers to a group of APIs designed to deliver a specific functionality (e.g., accounts, payments, insurance). Example values: 'v1.0', 'v2.1', or 'insurance:v1.1'."

        psu_identifiers : typing.Optional[PsuIdentifiers]

        account_ids : typing.Optional[typing.Sequence[str]]
            An array of account ids associated with the consent. The array must be populated once consent has been authorised.
            For payment consents, the array must always have one element - the debtor account from which the payment will be made
            For CBPII consents, the array must always have one element - the account for which CoF requests will be answered
            For AIS requests, the array may contain multiple values, representing each of the payment accounts for which an AIS service will be provided.

        supplementary_information : typing.Optional[typing.Dict[str, typing.Any]]
            Contains additional information at the discretion of the financial institution.

        payment_context : typing.Optional[typing.Dict[str, typing.Any]]

        connect_token : typing.Optional[str]
            A bearer token that will be sent as the `Authorization` header for calls to Ozone Connect made under this consent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ConsentValidateResponse]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            "consent/action/validate",
            method="POST",
            json={
                "id": id,
                "consentGroupId": consent_group_id,
                "requestUrl": request_url,
                "consentType": consent_type,
                "status": status,
                "request": convert_and_respect_annotation_metadata(
                    object_=request, annotation=AuthorizationDetails, direction="write"
                ),
                "requestHeaders": request_headers,
                "consentBody": convert_and_respect_annotation_metadata(
                    object_=consent_body, annotation=CbuaeConsentBody, direction="write"
                ),
                "authorizationChannel": authorization_channel,
                "interactionId": interaction_id,
                "tpp": convert_and_respect_annotation_metadata(object_=tpp, annotation=Tpp, direction="write"),
                "ozoneSupplementaryInformation": ozone_supplementary_information,
                "updatedAt": updated_at,
                "parId": par_id,
                "rarType": rar_type,
                "standardVersion": standard_version,
                "psuIdentifiers": convert_and_respect_annotation_metadata(
                    object_=psu_identifiers, annotation=PsuIdentifiers, direction="write"
                ),
                "accountIds": account_ids,
                "supplementaryInformation": supplementary_information,
                "paymentContext": payment_context,
                "ConnectToken": connect_token,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConsentValidateResponse,
                    parse_obj_as(
                        type_=ConsentValidateResponse,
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


class AsyncRawConsentActionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def augment_account_consent(
        self,
        *,
        id: str,
        consent_type: str,
        request: AuthorizationDetails,
        request_headers: typing.Dict[str, typing.Any],
        tpp: Tpp,
        consent_group_id: typing.Optional[str] = OMIT,
        request_url: typing.Optional[str] = OMIT,
        status: typing.Optional[AeConsentStatus] = OMIT,
        consent_body: typing.Optional[CbuaeConsentBody] = OMIT,
        authorization_channel: typing.Optional[NewConsentAuthorizationChannel] = OMIT,
        interaction_id: typing.Optional[str] = OMIT,
        ozone_supplementary_information: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        updated_at: typing.Optional[float] = OMIT,
        par_id: typing.Optional[str] = OMIT,
        rar_type: typing.Optional[str] = OMIT,
        standard_version: typing.Optional[str] = OMIT,
        psu_identifiers: typing.Optional[PsuIdentifiers] = OMIT,
        account_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        supplementary_information: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        payment_context: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        connect_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AugmentConsentResponse]:
        """
        The API is called by Ozone to allow a Financial Institution to augment additional information that may apply to the account consent

        The request body contains the entire consent record as stored in the Consent Manager.

        Parameters
        ----------
        id : str
            A unique identifier for the consent in uuid-v4 format.

        consent_type : str
            The type of the consent that is being created.

            Each financial institution's instance may support a different set of consent types
            The Consent Manager supports the creation of consents of different consent types depending on the standards supported.

            - cbuae-account-access-consents
            - cbuae-service-initiation-consents
            - cbuae-insurance-consents

        request : AuthorizationDetails

        request_headers : typing.Dict[str, typing.Any]
            The entire set of Http request headers that was received by Ozone from the TPP

        tpp : Tpp

        consent_group_id : typing.Optional[str]
            A unique identifier for the consent group in uuid-v4 format.
            The consent group id is used to group together consents that are related to each other.

        request_url : typing.Optional[str]
            The request url of Http request that was received by Ozone from the TPP

        status : typing.Optional[AeConsentStatus]

        consent_body : typing.Optional[CbuaeConsentBody]

        authorization_channel : typing.Optional[NewConsentAuthorizationChannel]

        interaction_id : typing.Optional[str]
            The heimdall interaction id that this consent is associated with.

        ozone_supplementary_information : typing.Optional[typing.Dict[str, typing.Any]]

        updated_at : typing.Optional[float]

        par_id : typing.Optional[str]
            A unique identifier for the PAR request that created this consent.
            The value matches the value of the request_uri returned by the post call to the PAR endpoint.

        rar_type : typing.Optional[str]
            The authorization detail type of the RAR request that resulted in this consent.
            This value matches the Type of the authorization_details element of the RAR request.
            Its value will be one of the authorization_details_types_supported on the well-known endpoint.

        standard_version : typing.Optional[str]
            The standardVersion field specifies the standardized version of an API set. An API set refers to a group of APIs designed to deliver a specific functionality (e.g., accounts, payments, insurance). Example values: 'v1.0', 'v2.1', or 'insurance:v1.1'."

        psu_identifiers : typing.Optional[PsuIdentifiers]

        account_ids : typing.Optional[typing.Sequence[str]]
            An array of account ids associated with the consent. The array must be populated once consent has been authorised.
            For payment consents, the array must always have one element - the debtor account from which the payment will be made
            For CBPII consents, the array must always have one element - the account for which CoF requests will be answered
            For AIS requests, the array may contain multiple values, representing each of the payment accounts for which an AIS service will be provided.

        supplementary_information : typing.Optional[typing.Dict[str, typing.Any]]
            Contains additional information at the discretion of the financial institution.

        payment_context : typing.Optional[typing.Dict[str, typing.Any]]

        connect_token : typing.Optional[str]
            A bearer token that will be sent as the `Authorization` header for calls to Ozone Connect made under this consent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AugmentConsentResponse]
            Indicates a successful operation

            The response consists of fields that must be augmented into the consent.

            These fields will be different for each consent type.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "consent/action/augment",
            method="POST",
            json={
                "id": id,
                "consentGroupId": consent_group_id,
                "requestUrl": request_url,
                "consentType": consent_type,
                "status": status,
                "request": convert_and_respect_annotation_metadata(
                    object_=request, annotation=AuthorizationDetails, direction="write"
                ),
                "requestHeaders": request_headers,
                "consentBody": convert_and_respect_annotation_metadata(
                    object_=consent_body, annotation=CbuaeConsentBody, direction="write"
                ),
                "authorizationChannel": authorization_channel,
                "interactionId": interaction_id,
                "tpp": convert_and_respect_annotation_metadata(object_=tpp, annotation=Tpp, direction="write"),
                "ozoneSupplementaryInformation": ozone_supplementary_information,
                "updatedAt": updated_at,
                "parId": par_id,
                "rarType": rar_type,
                "standardVersion": standard_version,
                "psuIdentifiers": convert_and_respect_annotation_metadata(
                    object_=psu_identifiers, annotation=PsuIdentifiers, direction="write"
                ),
                "accountIds": account_ids,
                "supplementaryInformation": supplementary_information,
                "paymentContext": payment_context,
                "ConnectToken": connect_token,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AugmentConsentResponse,
                    parse_obj_as(
                        type_=AugmentConsentResponse,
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

    async def validate_consent(
        self,
        *,
        id: str,
        consent_type: str,
        request: AuthorizationDetails,
        request_headers: typing.Dict[str, typing.Any],
        tpp: Tpp,
        consent_group_id: typing.Optional[str] = OMIT,
        request_url: typing.Optional[str] = OMIT,
        status: typing.Optional[AeConsentStatus] = OMIT,
        consent_body: typing.Optional[CbuaeConsentBody] = OMIT,
        authorization_channel: typing.Optional[NewConsentAuthorizationChannel] = OMIT,
        interaction_id: typing.Optional[str] = OMIT,
        ozone_supplementary_information: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        updated_at: typing.Optional[float] = OMIT,
        par_id: typing.Optional[str] = OMIT,
        rar_type: typing.Optional[str] = OMIT,
        standard_version: typing.Optional[str] = OMIT,
        psu_identifiers: typing.Optional[PsuIdentifiers] = OMIT,
        account_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        supplementary_information: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        payment_context: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        connect_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ConsentValidateResponse]:
        """
        The API is called by Ozone to allow a financial institution to carry out additional validations before a consent is created.

        The request body contains the entire consent along with contextual information.

        Typically this could be used for situations like:
        - soft validation of the debtor account (e.g. to ensure that it is a debtor account managed by the financial institution)
        - populating charges and exchange rate information

        Note that a financial institution only need to implement this API where it needs to correlate information in the consent payload
        with data held in its systems. If this is not the case, "local" validations can be configured in Ozone that do not require a remote call.

        The financial institution must return a response that includes a status. If the status is set to `valid`, the consent is saved and processing continues.

        If the status is set to `invalid` the processing fails and an error response is sent to the TPP.

        Parameters
        ----------
        id : str
            A unique identifier for the consent in uuid-v4 format.

        consent_type : str
            The type of the consent that is being created.

            Each financial institution's instance may support a different set of consent types
            The Consent Manager supports the creation of consents of different consent types depending on the standards supported.

            - cbuae-account-access-consents
            - cbuae-service-initiation-consents
            - cbuae-insurance-consents

        request : AuthorizationDetails

        request_headers : typing.Dict[str, typing.Any]
            The entire set of Http request headers that was received by Ozone from the TPP

        tpp : Tpp

        consent_group_id : typing.Optional[str]
            A unique identifier for the consent group in uuid-v4 format.
            The consent group id is used to group together consents that are related to each other.

        request_url : typing.Optional[str]
            The request url of Http request that was received by Ozone from the TPP

        status : typing.Optional[AeConsentStatus]

        consent_body : typing.Optional[CbuaeConsentBody]

        authorization_channel : typing.Optional[NewConsentAuthorizationChannel]

        interaction_id : typing.Optional[str]
            The heimdall interaction id that this consent is associated with.

        ozone_supplementary_information : typing.Optional[typing.Dict[str, typing.Any]]

        updated_at : typing.Optional[float]

        par_id : typing.Optional[str]
            A unique identifier for the PAR request that created this consent.
            The value matches the value of the request_uri returned by the post call to the PAR endpoint.

        rar_type : typing.Optional[str]
            The authorization detail type of the RAR request that resulted in this consent.
            This value matches the Type of the authorization_details element of the RAR request.
            Its value will be one of the authorization_details_types_supported on the well-known endpoint.

        standard_version : typing.Optional[str]
            The standardVersion field specifies the standardized version of an API set. An API set refers to a group of APIs designed to deliver a specific functionality (e.g., accounts, payments, insurance). Example values: 'v1.0', 'v2.1', or 'insurance:v1.1'."

        psu_identifiers : typing.Optional[PsuIdentifiers]

        account_ids : typing.Optional[typing.Sequence[str]]
            An array of account ids associated with the consent. The array must be populated once consent has been authorised.
            For payment consents, the array must always have one element - the debtor account from which the payment will be made
            For CBPII consents, the array must always have one element - the account for which CoF requests will be answered
            For AIS requests, the array may contain multiple values, representing each of the payment accounts for which an AIS service will be provided.

        supplementary_information : typing.Optional[typing.Dict[str, typing.Any]]
            Contains additional information at the discretion of the financial institution.

        payment_context : typing.Optional[typing.Dict[str, typing.Any]]

        connect_token : typing.Optional[str]
            A bearer token that will be sent as the `Authorization` header for calls to Ozone Connect made under this consent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ConsentValidateResponse]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            "consent/action/validate",
            method="POST",
            json={
                "id": id,
                "consentGroupId": consent_group_id,
                "requestUrl": request_url,
                "consentType": consent_type,
                "status": status,
                "request": convert_and_respect_annotation_metadata(
                    object_=request, annotation=AuthorizationDetails, direction="write"
                ),
                "requestHeaders": request_headers,
                "consentBody": convert_and_respect_annotation_metadata(
                    object_=consent_body, annotation=CbuaeConsentBody, direction="write"
                ),
                "authorizationChannel": authorization_channel,
                "interactionId": interaction_id,
                "tpp": convert_and_respect_annotation_metadata(object_=tpp, annotation=Tpp, direction="write"),
                "ozoneSupplementaryInformation": ozone_supplementary_information,
                "updatedAt": updated_at,
                "parId": par_id,
                "rarType": rar_type,
                "standardVersion": standard_version,
                "psuIdentifiers": convert_and_respect_annotation_metadata(
                    object_=psu_identifiers, annotation=PsuIdentifiers, direction="write"
                ),
                "accountIds": account_ids,
                "supplementaryInformation": supplementary_information,
                "paymentContext": payment_context,
                "ConnectToken": connect_token,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConsentValidateResponse,
                    parse_obj_as(
                        type_=ConsentValidateResponse,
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
