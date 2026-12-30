

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ae_consent_status import AeConsentStatus
from ..types.authorization_details import AuthorizationDetails
from ..types.cbuae_consent_body import CbuaeConsentBody
from ..types.new_consent_authorization_channel import NewConsentAuthorizationChannel
from ..types.psu_identifiers import PsuIdentifiers
from ..types.tpp import Tpp
from .raw_client import AsyncRawConsentEventsClient, RawConsentEventsClient
from .types.consent_event_request_operation import ConsentEventRequestOperation


OMIT = typing.cast(typing.Any, ...)


class ConsentEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConsentEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConsentEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConsentEventsClient
        """
        return self._raw_client

    def consent_event(
        self,
        operation: ConsentEventRequestOperation,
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
    ) -> None:
        """
        Used by financial institution to get a notification for updated consent.

        Parameters
        ----------
        operation : ConsentEventRequestOperation
            specifies whether this is a POST or PATCH operation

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
        None

        Examples
        --------
        from fern.consent_events import ConsentEventRequestOperation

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
        client.consent_events.consent_event(
            operation=ConsentEventRequestOperation.POST,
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
        _response = self._raw_client.consent_event(
            operation,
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


class AsyncConsentEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConsentEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConsentEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConsentEventsClient
        """
        return self._raw_client

    async def consent_event(
        self,
        operation: ConsentEventRequestOperation,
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
    ) -> None:
        """
        Used by financial institution to get a notification for updated consent.

        Parameters
        ----------
        operation : ConsentEventRequestOperation
            specifies whether this is a POST or PATCH operation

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
        None

        Examples
        --------
        import asyncio

        from fern.consent_events import ConsentEventRequestOperation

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
            await client.consent_events.consent_event(
                operation=ConsentEventRequestOperation.POST,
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
        _response = await self._raw_client.consent_event(
            operation,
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
