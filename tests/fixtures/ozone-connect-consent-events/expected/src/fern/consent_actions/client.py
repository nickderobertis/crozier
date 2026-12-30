

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ae_consent_status import AeConsentStatus
from ..types.augment_consent_response import AugmentConsentResponse
from ..types.authorization_details import AuthorizationDetails
from ..types.cbuae_consent_body import CbuaeConsentBody
from ..types.consent_validate_response import ConsentValidateResponse
from ..types.new_consent_authorization_channel import NewConsentAuthorizationChannel
from ..types.psu_identifiers import PsuIdentifiers
from ..types.tpp import Tpp
from .raw_client import AsyncRawConsentActionsClient, RawConsentActionsClient


OMIT = typing.cast(typing.Any, ...)


class ConsentActionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConsentActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConsentActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConsentActionsClient
        """
        return self._raw_client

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
    ) -> AugmentConsentResponse:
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
        AugmentConsentResponse
            Indicates a successful operation

            The response consists of fields that must be augmented into the consent.

            These fields will be different for each consent type.

        Examples
        --------
        from fern import (
            AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12,
            FernApi,
            SoftwareStatementProperties,
            Tpp,
        )

        client = FernApi(
            o3provider_id="YOUR_O3PROVIDER_ID",
            o3aspsp_id="YOUR_O3ASPSP_ID",
            o3caller_org_id="YOUR_O3CALLER_ORG_ID",
            o3caller_client_id="YOUR_O3CALLER_CLIENT_ID",
            o3caller_software_statement_id="YOUR_O3CALLER_SOFTWARE_STATEMENT_ID",
            o3api_uri="YOUR_O3API_URI",
            o3api_operation="YOUR_O3API_OPERATION",
            o3consent_id="YOUR_O3CONSENT_ID",
            o3caller_interaction_id="YOUR_O3CALLER_INTERACTION_ID",
            o3ozone_interaction_id="YOUR_O3OZONE_INTERACTION_ID",
            o3psu_identifier="YOUR_O3PSU_IDENTIFIER",
            api_key="YOUR_API_KEY",
        )
        client.consent_actions.augment_account_consent(
            id="id",
            consent_type="consentType",
            request=AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12(),
            request_headers={"key": "value"},
            tpp=Tpp(
                client_id="clientId",
                tpp_id="tppId",
                tpp_name="tppName",
                software_statement_id="softwareStatementId",
                decoded_ssa=SoftwareStatementProperties(),
                org_id="orgId",
            ),
        )
        """
        _response = self._raw_client.augment_account_consent(
            id=id,
            consent_type=consent_type,
            request=request,
            request_headers=request_headers,
            tpp=tpp,
            consent_group_id=consent_group_id,
            request_url=request_url,
            status=status,
            consent_body=consent_body,
            authorization_channel=authorization_channel,
            interaction_id=interaction_id,
            ozone_supplementary_information=ozone_supplementary_information,
            updated_at=updated_at,
            par_id=par_id,
            rar_type=rar_type,
            standard_version=standard_version,
            psu_identifiers=psu_identifiers,
            account_ids=account_ids,
            supplementary_information=supplementary_information,
            payment_context=payment_context,
            connect_token=connect_token,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ConsentValidateResponse:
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
        ConsentValidateResponse
            successful operation

        Examples
        --------
        from fern import (
            AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12,
            FernApi,
            SoftwareStatementProperties,
            Tpp,
        )

        client = FernApi(
            o3provider_id="YOUR_O3PROVIDER_ID",
            o3aspsp_id="YOUR_O3ASPSP_ID",
            o3caller_org_id="YOUR_O3CALLER_ORG_ID",
            o3caller_client_id="YOUR_O3CALLER_CLIENT_ID",
            o3caller_software_statement_id="YOUR_O3CALLER_SOFTWARE_STATEMENT_ID",
            o3api_uri="YOUR_O3API_URI",
            o3api_operation="YOUR_O3API_OPERATION",
            o3consent_id="YOUR_O3CONSENT_ID",
            o3caller_interaction_id="YOUR_O3CALLER_INTERACTION_ID",
            o3ozone_interaction_id="YOUR_O3OZONE_INTERACTION_ID",
            o3psu_identifier="YOUR_O3PSU_IDENTIFIER",
            api_key="YOUR_API_KEY",
        )
        client.consent_actions.validate_consent(
            id="id",
            consent_type="consentType",
            request=AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12(),
            request_headers={"key": "value"},
            tpp=Tpp(
                client_id="clientId",
                tpp_id="tppId",
                tpp_name="tppName",
                software_statement_id="softwareStatementId",
                decoded_ssa=SoftwareStatementProperties(),
                org_id="orgId",
            ),
        )
        """
        _response = self._raw_client.validate_consent(
            id=id,
            consent_type=consent_type,
            request=request,
            request_headers=request_headers,
            tpp=tpp,
            consent_group_id=consent_group_id,
            request_url=request_url,
            status=status,
            consent_body=consent_body,
            authorization_channel=authorization_channel,
            interaction_id=interaction_id,
            ozone_supplementary_information=ozone_supplementary_information,
            updated_at=updated_at,
            par_id=par_id,
            rar_type=rar_type,
            standard_version=standard_version,
            psu_identifiers=psu_identifiers,
            account_ids=account_ids,
            supplementary_information=supplementary_information,
            payment_context=payment_context,
            connect_token=connect_token,
            request_options=request_options,
        )
        return _response.data


class AsyncConsentActionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConsentActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConsentActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConsentActionsClient
        """
        return self._raw_client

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
    ) -> AugmentConsentResponse:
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
        AugmentConsentResponse
            Indicates a successful operation

            The response consists of fields that must be augmented into the consent.

            These fields will be different for each consent type.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12,
            SoftwareStatementProperties,
            Tpp,
        )

        client = AsyncFernApi(
            o3provider_id="YOUR_O3PROVIDER_ID",
            o3aspsp_id="YOUR_O3ASPSP_ID",
            o3caller_org_id="YOUR_O3CALLER_ORG_ID",
            o3caller_client_id="YOUR_O3CALLER_CLIENT_ID",
            o3caller_software_statement_id="YOUR_O3CALLER_SOFTWARE_STATEMENT_ID",
            o3api_uri="YOUR_O3API_URI",
            o3api_operation="YOUR_O3API_OPERATION",
            o3consent_id="YOUR_O3CONSENT_ID",
            o3caller_interaction_id="YOUR_O3CALLER_INTERACTION_ID",
            o3ozone_interaction_id="YOUR_O3OZONE_INTERACTION_ID",
            o3psu_identifier="YOUR_O3PSU_IDENTIFIER",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.consent_actions.augment_account_consent(
                id="id",
                consent_type="consentType",
                request=AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12(),
                request_headers={"key": "value"},
                tpp=Tpp(
                    client_id="clientId",
                    tpp_id="tppId",
                    tpp_name="tppName",
                    software_statement_id="softwareStatementId",
                    decoded_ssa=SoftwareStatementProperties(),
                    org_id="orgId",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.augment_account_consent(
            id=id,
            consent_type=consent_type,
            request=request,
            request_headers=request_headers,
            tpp=tpp,
            consent_group_id=consent_group_id,
            request_url=request_url,
            status=status,
            consent_body=consent_body,
            authorization_channel=authorization_channel,
            interaction_id=interaction_id,
            ozone_supplementary_information=ozone_supplementary_information,
            updated_at=updated_at,
            par_id=par_id,
            rar_type=rar_type,
            standard_version=standard_version,
            psu_identifiers=psu_identifiers,
            account_ids=account_ids,
            supplementary_information=supplementary_information,
            payment_context=payment_context,
            connect_token=connect_token,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ConsentValidateResponse:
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
        ConsentValidateResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12,
            SoftwareStatementProperties,
            Tpp,
        )

        client = AsyncFernApi(
            o3provider_id="YOUR_O3PROVIDER_ID",
            o3aspsp_id="YOUR_O3ASPSP_ID",
            o3caller_org_id="YOUR_O3CALLER_ORG_ID",
            o3caller_client_id="YOUR_O3CALLER_CLIENT_ID",
            o3caller_software_statement_id="YOUR_O3CALLER_SOFTWARE_STATEMENT_ID",
            o3api_uri="YOUR_O3API_URI",
            o3api_operation="YOUR_O3API_OPERATION",
            o3consent_id="YOUR_O3CONSENT_ID",
            o3caller_interaction_id="YOUR_O3CALLER_INTERACTION_ID",
            o3ozone_interaction_id="YOUR_O3OZONE_INTERACTION_ID",
            o3psu_identifier="YOUR_O3PSU_IDENTIFIER",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.consent_actions.validate_consent(
                id="id",
                consent_type="consentType",
                request=AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12(),
                request_headers={"key": "value"},
                tpp=Tpp(
                    client_id="clientId",
                    tpp_id="tppId",
                    tpp_name="tppName",
                    software_statement_id="softwareStatementId",
                    decoded_ssa=SoftwareStatementProperties(),
                    org_id="orgId",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_consent(
            id=id,
            consent_type=consent_type,
            request=request,
            request_headers=request_headers,
            tpp=tpp,
            consent_group_id=consent_group_id,
            request_url=request_url,
            status=status,
            consent_body=consent_body,
            authorization_channel=authorization_channel,
            interaction_id=interaction_id,
            ozone_supplementary_information=ozone_supplementary_information,
            updated_at=updated_at,
            par_id=par_id,
            rar_type=rar_type,
            standard_version=standard_version,
            psu_identifiers=psu_identifiers,
            account_ids=account_ids,
            supplementary_information=supplementary_information,
            payment_context=payment_context,
            connect_token=connect_token,
            request_options=request_options,
        )
        return _response.data
