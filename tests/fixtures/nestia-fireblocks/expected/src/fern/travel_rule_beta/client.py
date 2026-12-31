

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.travel_rule_address import TravelRuleAddress
from ..types.travel_rule_get_all_vas_ps_response import TravelRuleGetAllVasPsResponse
from ..types.travel_rule_ownership_proof import TravelRuleOwnershipProof
from ..types.travel_rule_pii_ivms import TravelRulePiiIvms
from ..types.travel_rule_transaction_blockchain_info import TravelRuleTransactionBlockchainInfo
from ..types.travel_rule_update_vasp_details import TravelRuleUpdateVaspDetails
from ..types.travel_rule_validate_transaction_response import TravelRuleValidateTransactionResponse
from ..types.travel_rule_vasp import TravelRuleVasp
from .raw_client import AsyncRawTravelRuleBetaClient, RawTravelRuleBetaClient


OMIT = typing.cast(typing.Any, ...)


class TravelRuleBetaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTravelRuleBetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTravelRuleBetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTravelRuleBetaClient
        """
        return self._raw_client

    def travel_rule_api_controller_validate(
        self,
        *,
        transaction_asset: str,
        destination: str,
        transaction_amount: str,
        originator_vas_pdid: str,
        originator_equals_beneficiary: bool,
        travel_rule_behavior: bool,
        beneficiary_vas_pdid: str,
        beneficiary_vas_pname: str,
        beneficiary_name: str,
        beneficiary_account_number: str,
        beneficiary_address: TravelRuleAddress,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TravelRuleValidateTransactionResponse:
        """
        Validate Travel Rule transactions.

        Checks what beneficiary VASP details are required by your jurisdiction and the beneficiary's jurisdiction.

        **Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

        To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        transaction_asset : str
            Transaction asset symbol BTC,ETH)

        destination : str
            Transaction destination address

        transaction_amount : str
            Transaction amount in the transaction asset

        originator_vas_pdid : str
            This is the identifier assigned to your VASP

        originator_equals_beneficiary : bool
            "True" if the originator and beneficiary is the same person and you therefore do not need to collect any information. "False" if it is a third-party transfer.

        travel_rule_behavior : bool
            This will also check if the transaction is a TRAVEL_RULE in the beneficiary VASP's jurisdiction

        beneficiary_vas_pdid : str
            This is the identifier assigned to the VASP the funds are being sent to

        beneficiary_vas_pname : str
            Beneficiary VASP name

        beneficiary_name : str
            Beneficiary  name

        beneficiary_account_number : str
            Beneficiary  name

        beneficiary_address : TravelRuleAddress
            Beneficiary  name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TravelRuleValidateTransactionResponse
            Transaction validated successfully

        Examples
        --------
        from fern import FernApi, TravelRuleAddress

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.travel_rule_beta.travel_rule_api_controller_validate(
            transaction_asset="BTC",
            destination="bc1qxy2kgdygjrsqtzq2n0yrf1234p83kkfjhx0wlh",
            transaction_amount="10",
            originator_vas_pdid="did:ethr:0x44957e75d6ce4a5bf37aae117da86422c848f7c2",
            originator_equals_beneficiary=False,
            travel_rule_behavior=True,
            beneficiary_vas_pdid="did:ethr:0x46a7ed5813ce735387df2bfb245bd7722e0de992",
            beneficiary_vas_pname="HelloCrypto",
            beneficiary_name="John Doe",
            beneficiary_account_number="1234-1234-1234-12234",
            beneficiary_address=TravelRuleAddress(
                street="1234 Example St",
                city="New York",
                state="NY",
                postal_code="10001",
            ),
        )
        """
        _response = self._raw_client.travel_rule_api_controller_validate(
            transaction_asset=transaction_asset,
            destination=destination,
            transaction_amount=transaction_amount,
            originator_vas_pdid=originator_vas_pdid,
            originator_equals_beneficiary=originator_equals_beneficiary,
            travel_rule_behavior=travel_rule_behavior,
            beneficiary_vas_pdid=beneficiary_vas_pdid,
            beneficiary_vas_pname=beneficiary_vas_pname,
            beneficiary_name=beneficiary_name,
            beneficiary_account_number=beneficiary_account_number,
            beneficiary_address=beneficiary_address,
            request_options=request_options,
        )
        return _response.data

    def travel_rule_api_controller_validate_full(
        self,
        *,
        transaction_asset: str,
        transaction_amount: str,
        originator_did: str,
        beneficiary_did: str,
        originator_vas_pdid: str,
        beneficiary_vas_pdid: str,
        beneficiary_vas_pname: str,
        transaction_blockchain_info: TravelRuleTransactionBlockchainInfo,
        originator: TravelRulePiiIvms,
        beneficiary: TravelRulePiiIvms,
        encrypted: str,
        protocol: str,
        notification_email: str,
        skip_beneficiary_data_validation: bool,
        travel_rule_behavior: bool,
        originator_proof: TravelRuleOwnershipProof,
        beneficiary_proof: TravelRuleOwnershipProof,
        pii: TravelRulePiiIvms,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TravelRuleValidateTransactionResponse:
        """
        Validate Full Travel Rule transactions.

        Checks for all required information on the originator and beneficiary VASPs.

        **Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

        To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        transaction_asset : str
            The asset involved in the transaction

        transaction_amount : str
            The amount of the transaction

        originator_did : str
            The DID of the transaction originator

        beneficiary_did : str
            The DID of the transaction beneficiary

        originator_vas_pdid : str
            The VASP ID of the transaction originator

        beneficiary_vas_pdid : str
            The VASP ID of the transaction beneficiary

        beneficiary_vas_pname : str
            The name of the VASP acting as the beneficiary

        transaction_blockchain_info : TravelRuleTransactionBlockchainInfo
            Information about the blockchain transaction

        originator : TravelRulePiiIvms
            Information about the originator of the transaction

        beneficiary : TravelRulePiiIvms
            Information about the beneficiary of the transaction

        encrypted : str
            Encrypted data related to the transaction

        protocol : str
            The protocol used to perform the travel rule

        notification_email : str
            The email address where a notification should be sent upon completion of the travel rule

        skip_beneficiary_data_validation : bool
            Whether to skip validation of beneficiary data

        travel_rule_behavior : bool
            Whether to check if the transaction is a TRAVEL_RULE in the beneficiary VASP's jurisdiction

        originator_proof : TravelRuleOwnershipProof
            Ownership proof related to the originator of the transaction

        beneficiary_proof : TravelRuleOwnershipProof
            Ownership proof related to the beneficiary of the transaction

        pii : TravelRulePiiIvms
            Personal identifiable information related to the transaction

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TravelRuleValidateTransactionResponse
            Transaction validated successfully

        Examples
        --------
        from fern import (
            FernApi,
            TravelRuleOwnershipProof,
            TravelRulePiiIvms,
            TravelRuleTransactionBlockchainInfo,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.travel_rule_beta.travel_rule_api_controller_validate_full(
            transaction_asset="transactionAsset",
            transaction_amount="transactionAmount",
            originator_did="originatorDid",
            beneficiary_did="beneficiaryDid",
            originator_vas_pdid="originatorVASPdid",
            beneficiary_vas_pdid="beneficiaryVASPdid",
            beneficiary_vas_pname="beneficiaryVASPname",
            transaction_blockchain_info=TravelRuleTransactionBlockchainInfo(
                tx_hash="txHash",
                origin="origin",
                destination="destination",
            ),
            originator=TravelRulePiiIvms(
                full_name="fullName",
                date_of_birth="dateOfBirth",
                place_of_birth="placeOfBirth",
                address="address",
                identification_number="identificationNumber",
                nationality="nationality",
                country_of_residence="countryOfResidence",
                tax_identification_number="taxIdentificationNumber",
                customer_number="customerNumber",
            ),
            beneficiary=TravelRulePiiIvms(
                full_name="fullName",
                date_of_birth="dateOfBirth",
                place_of_birth="placeOfBirth",
                address="address",
                identification_number="identificationNumber",
                nationality="nationality",
                country_of_residence="countryOfResidence",
                tax_identification_number="taxIdentificationNumber",
                customer_number="customerNumber",
            ),
            encrypted="encrypted",
            protocol="protocol",
            notification_email="notificationEmail",
            skip_beneficiary_data_validation=True,
            travel_rule_behavior=True,
            originator_proof=TravelRuleOwnershipProof(
                type="passport",
                id="123456789",
                name="Alice",
                country="US",
                issue_date="2022-01-01",
                issuer="US Government",
            ),
            beneficiary_proof=TravelRuleOwnershipProof(
                type="passport",
                id="123456789",
                name="Alice",
                country="US",
                issue_date="2022-01-01",
                issuer="US Government",
            ),
            pii=TravelRulePiiIvms(
                full_name="fullName",
                date_of_birth="dateOfBirth",
                place_of_birth="placeOfBirth",
                address="address",
                identification_number="identificationNumber",
                nationality="nationality",
                country_of_residence="countryOfResidence",
                tax_identification_number="taxIdentificationNumber",
                customer_number="customerNumber",
            ),
        )
        """
        _response = self._raw_client.travel_rule_api_controller_validate_full(
            transaction_asset=transaction_asset,
            transaction_amount=transaction_amount,
            originator_did=originator_did,
            beneficiary_did=beneficiary_did,
            originator_vas_pdid=originator_vas_pdid,
            beneficiary_vas_pdid=beneficiary_vas_pdid,
            beneficiary_vas_pname=beneficiary_vas_pname,
            transaction_blockchain_info=transaction_blockchain_info,
            originator=originator,
            beneficiary=beneficiary,
            encrypted=encrypted,
            protocol=protocol,
            notification_email=notification_email,
            skip_beneficiary_data_validation=skip_beneficiary_data_validation,
            travel_rule_behavior=travel_rule_behavior,
            originator_proof=originator_proof,
            beneficiary_proof=beneficiary_proof,
            pii=pii,
            request_options=request_options,
        )
        return _response.data

    def travel_rule_api_controller_find_vasp(
        self, did: str, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> TravelRuleVasp:
        """
        Get VASP Details.

        Returns information about a VASP that has the specified DID.

        **Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

        To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        did : str

        fields : typing.Optional[str]
            CSV of fields to return (all, "blank" or see list of all field names below)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TravelRuleVasp
            Transaction validated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.travel_rule_beta.travel_rule_api_controller_find_vasp(
            did="did",
        )
        """
        _response = self._raw_client.travel_rule_api_controller_find_vasp(
            did, fields=fields, request_options=request_options
        )
        return _response.data

    def travel_rule_api_controller_find_all_vasp(
        self,
        *,
        order: typing.Optional[str] = None,
        per_page: typing.Optional[float] = None,
        page: typing.Optional[float] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TravelRuleGetAllVasPsResponse:
        """
        Get All VASPs.

        Returns a list of VASPs. VASPs can be searched and sorted and results are paginated.

        **Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

        To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        order : typing.Optional[str]
            Field to order by

        per_page : typing.Optional[float]
            Records per page

        page : typing.Optional[float]
            Page number

        fields : typing.Optional[str]
            CSV of fields to return (all, "blank" or see list of all field names below)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TravelRuleGetAllVasPsResponse
            Get all VASPs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.travel_rule_beta.travel_rule_api_controller_find_all_vasp()
        """
        _response = self._raw_client.travel_rule_api_controller_find_all_vasp(
            order=order, per_page=per_page, page=page, fields=fields, request_options=request_options
        )
        return _response.data

    def travel_rule_api_controller_update_vasp(
        self, *, did: str, pii_didkey: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TravelRuleUpdateVaspDetails:
        """
        Update VASP Details.

        Updates a VASP with the provided parameters. Use this endpoint to add your public jsonDIDkey generated by Notabene.

        **Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

        To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        did : str
            The decentralized identifier of the VASP

        pii_didkey : str
            The PII DID key of the VASP

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TravelRuleUpdateVaspDetails
            VASP updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.travel_rule_beta.travel_rule_api_controller_update_vasp(
            did="did:ethr:0x44957e75d6ce4a5bf37aae117da86422c848f7c2",
            pii_didkey="did:key:z6Mks5CZRaiooKYhq5TwtXQC1gWhwiZnmiKfFrMnYY62MhYf",
        )
        """
        _response = self._raw_client.travel_rule_api_controller_update_vasp(
            did=did, pii_didkey=pii_didkey, request_options=request_options
        )
        return _response.data


class AsyncTravelRuleBetaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTravelRuleBetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTravelRuleBetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTravelRuleBetaClient
        """
        return self._raw_client

    async def travel_rule_api_controller_validate(
        self,
        *,
        transaction_asset: str,
        destination: str,
        transaction_amount: str,
        originator_vas_pdid: str,
        originator_equals_beneficiary: bool,
        travel_rule_behavior: bool,
        beneficiary_vas_pdid: str,
        beneficiary_vas_pname: str,
        beneficiary_name: str,
        beneficiary_account_number: str,
        beneficiary_address: TravelRuleAddress,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TravelRuleValidateTransactionResponse:
        """
        Validate Travel Rule transactions.

        Checks what beneficiary VASP details are required by your jurisdiction and the beneficiary's jurisdiction.

        **Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

        To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        transaction_asset : str
            Transaction asset symbol BTC,ETH)

        destination : str
            Transaction destination address

        transaction_amount : str
            Transaction amount in the transaction asset

        originator_vas_pdid : str
            This is the identifier assigned to your VASP

        originator_equals_beneficiary : bool
            "True" if the originator and beneficiary is the same person and you therefore do not need to collect any information. "False" if it is a third-party transfer.

        travel_rule_behavior : bool
            This will also check if the transaction is a TRAVEL_RULE in the beneficiary VASP's jurisdiction

        beneficiary_vas_pdid : str
            This is the identifier assigned to the VASP the funds are being sent to

        beneficiary_vas_pname : str
            Beneficiary VASP name

        beneficiary_name : str
            Beneficiary  name

        beneficiary_account_number : str
            Beneficiary  name

        beneficiary_address : TravelRuleAddress
            Beneficiary  name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TravelRuleValidateTransactionResponse
            Transaction validated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TravelRuleAddress

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.travel_rule_beta.travel_rule_api_controller_validate(
                transaction_asset="BTC",
                destination="bc1qxy2kgdygjrsqtzq2n0yrf1234p83kkfjhx0wlh",
                transaction_amount="10",
                originator_vas_pdid="did:ethr:0x44957e75d6ce4a5bf37aae117da86422c848f7c2",
                originator_equals_beneficiary=False,
                travel_rule_behavior=True,
                beneficiary_vas_pdid="did:ethr:0x46a7ed5813ce735387df2bfb245bd7722e0de992",
                beneficiary_vas_pname="HelloCrypto",
                beneficiary_name="John Doe",
                beneficiary_account_number="1234-1234-1234-12234",
                beneficiary_address=TravelRuleAddress(
                    street="1234 Example St",
                    city="New York",
                    state="NY",
                    postal_code="10001",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.travel_rule_api_controller_validate(
            transaction_asset=transaction_asset,
            destination=destination,
            transaction_amount=transaction_amount,
            originator_vas_pdid=originator_vas_pdid,
            originator_equals_beneficiary=originator_equals_beneficiary,
            travel_rule_behavior=travel_rule_behavior,
            beneficiary_vas_pdid=beneficiary_vas_pdid,
            beneficiary_vas_pname=beneficiary_vas_pname,
            beneficiary_name=beneficiary_name,
            beneficiary_account_number=beneficiary_account_number,
            beneficiary_address=beneficiary_address,
            request_options=request_options,
        )
        return _response.data

    async def travel_rule_api_controller_validate_full(
        self,
        *,
        transaction_asset: str,
        transaction_amount: str,
        originator_did: str,
        beneficiary_did: str,
        originator_vas_pdid: str,
        beneficiary_vas_pdid: str,
        beneficiary_vas_pname: str,
        transaction_blockchain_info: TravelRuleTransactionBlockchainInfo,
        originator: TravelRulePiiIvms,
        beneficiary: TravelRulePiiIvms,
        encrypted: str,
        protocol: str,
        notification_email: str,
        skip_beneficiary_data_validation: bool,
        travel_rule_behavior: bool,
        originator_proof: TravelRuleOwnershipProof,
        beneficiary_proof: TravelRuleOwnershipProof,
        pii: TravelRulePiiIvms,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TravelRuleValidateTransactionResponse:
        """
        Validate Full Travel Rule transactions.

        Checks for all required information on the originator and beneficiary VASPs.

        **Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

        To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        transaction_asset : str
            The asset involved in the transaction

        transaction_amount : str
            The amount of the transaction

        originator_did : str
            The DID of the transaction originator

        beneficiary_did : str
            The DID of the transaction beneficiary

        originator_vas_pdid : str
            The VASP ID of the transaction originator

        beneficiary_vas_pdid : str
            The VASP ID of the transaction beneficiary

        beneficiary_vas_pname : str
            The name of the VASP acting as the beneficiary

        transaction_blockchain_info : TravelRuleTransactionBlockchainInfo
            Information about the blockchain transaction

        originator : TravelRulePiiIvms
            Information about the originator of the transaction

        beneficiary : TravelRulePiiIvms
            Information about the beneficiary of the transaction

        encrypted : str
            Encrypted data related to the transaction

        protocol : str
            The protocol used to perform the travel rule

        notification_email : str
            The email address where a notification should be sent upon completion of the travel rule

        skip_beneficiary_data_validation : bool
            Whether to skip validation of beneficiary data

        travel_rule_behavior : bool
            Whether to check if the transaction is a TRAVEL_RULE in the beneficiary VASP's jurisdiction

        originator_proof : TravelRuleOwnershipProof
            Ownership proof related to the originator of the transaction

        beneficiary_proof : TravelRuleOwnershipProof
            Ownership proof related to the beneficiary of the transaction

        pii : TravelRulePiiIvms
            Personal identifiable information related to the transaction

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TravelRuleValidateTransactionResponse
            Transaction validated successfully

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            TravelRuleOwnershipProof,
            TravelRulePiiIvms,
            TravelRuleTransactionBlockchainInfo,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.travel_rule_beta.travel_rule_api_controller_validate_full(
                transaction_asset="transactionAsset",
                transaction_amount="transactionAmount",
                originator_did="originatorDid",
                beneficiary_did="beneficiaryDid",
                originator_vas_pdid="originatorVASPdid",
                beneficiary_vas_pdid="beneficiaryVASPdid",
                beneficiary_vas_pname="beneficiaryVASPname",
                transaction_blockchain_info=TravelRuleTransactionBlockchainInfo(
                    tx_hash="txHash",
                    origin="origin",
                    destination="destination",
                ),
                originator=TravelRulePiiIvms(
                    full_name="fullName",
                    date_of_birth="dateOfBirth",
                    place_of_birth="placeOfBirth",
                    address="address",
                    identification_number="identificationNumber",
                    nationality="nationality",
                    country_of_residence="countryOfResidence",
                    tax_identification_number="taxIdentificationNumber",
                    customer_number="customerNumber",
                ),
                beneficiary=TravelRulePiiIvms(
                    full_name="fullName",
                    date_of_birth="dateOfBirth",
                    place_of_birth="placeOfBirth",
                    address="address",
                    identification_number="identificationNumber",
                    nationality="nationality",
                    country_of_residence="countryOfResidence",
                    tax_identification_number="taxIdentificationNumber",
                    customer_number="customerNumber",
                ),
                encrypted="encrypted",
                protocol="protocol",
                notification_email="notificationEmail",
                skip_beneficiary_data_validation=True,
                travel_rule_behavior=True,
                originator_proof=TravelRuleOwnershipProof(
                    type="passport",
                    id="123456789",
                    name="Alice",
                    country="US",
                    issue_date="2022-01-01",
                    issuer="US Government",
                ),
                beneficiary_proof=TravelRuleOwnershipProof(
                    type="passport",
                    id="123456789",
                    name="Alice",
                    country="US",
                    issue_date="2022-01-01",
                    issuer="US Government",
                ),
                pii=TravelRulePiiIvms(
                    full_name="fullName",
                    date_of_birth="dateOfBirth",
                    place_of_birth="placeOfBirth",
                    address="address",
                    identification_number="identificationNumber",
                    nationality="nationality",
                    country_of_residence="countryOfResidence",
                    tax_identification_number="taxIdentificationNumber",
                    customer_number="customerNumber",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.travel_rule_api_controller_validate_full(
            transaction_asset=transaction_asset,
            transaction_amount=transaction_amount,
            originator_did=originator_did,
            beneficiary_did=beneficiary_did,
            originator_vas_pdid=originator_vas_pdid,
            beneficiary_vas_pdid=beneficiary_vas_pdid,
            beneficiary_vas_pname=beneficiary_vas_pname,
            transaction_blockchain_info=transaction_blockchain_info,
            originator=originator,
            beneficiary=beneficiary,
            encrypted=encrypted,
            protocol=protocol,
            notification_email=notification_email,
            skip_beneficiary_data_validation=skip_beneficiary_data_validation,
            travel_rule_behavior=travel_rule_behavior,
            originator_proof=originator_proof,
            beneficiary_proof=beneficiary_proof,
            pii=pii,
            request_options=request_options,
        )
        return _response.data

    async def travel_rule_api_controller_find_vasp(
        self, did: str, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> TravelRuleVasp:
        """
        Get VASP Details.

        Returns information about a VASP that has the specified DID.

        **Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

        To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        did : str

        fields : typing.Optional[str]
            CSV of fields to return (all, "blank" or see list of all field names below)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TravelRuleVasp
            Transaction validated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.travel_rule_beta.travel_rule_api_controller_find_vasp(
                did="did",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.travel_rule_api_controller_find_vasp(
            did, fields=fields, request_options=request_options
        )
        return _response.data

    async def travel_rule_api_controller_find_all_vasp(
        self,
        *,
        order: typing.Optional[str] = None,
        per_page: typing.Optional[float] = None,
        page: typing.Optional[float] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TravelRuleGetAllVasPsResponse:
        """
        Get All VASPs.

        Returns a list of VASPs. VASPs can be searched and sorted and results are paginated.

        **Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

        To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        order : typing.Optional[str]
            Field to order by

        per_page : typing.Optional[float]
            Records per page

        page : typing.Optional[float]
            Page number

        fields : typing.Optional[str]
            CSV of fields to return (all, "blank" or see list of all field names below)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TravelRuleGetAllVasPsResponse
            Get all VASPs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.travel_rule_beta.travel_rule_api_controller_find_all_vasp()


        asyncio.run(main())
        """
        _response = await self._raw_client.travel_rule_api_controller_find_all_vasp(
            order=order, per_page=per_page, page=page, fields=fields, request_options=request_options
        )
        return _response.data

    async def travel_rule_api_controller_update_vasp(
        self, *, did: str, pii_didkey: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TravelRuleUpdateVaspDetails:
        """
        Update VASP Details.

        Updates a VASP with the provided parameters. Use this endpoint to add your public jsonDIDkey generated by Notabene.

        **Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

        To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).

        Parameters
        ----------
        did : str
            The decentralized identifier of the VASP

        pii_didkey : str
            The PII DID key of the VASP

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TravelRuleUpdateVaspDetails
            VASP updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.travel_rule_beta.travel_rule_api_controller_update_vasp(
                did="did:ethr:0x44957e75d6ce4a5bf37aae117da86422c848f7c2",
                pii_didkey="did:key:z6Mks5CZRaiooKYhq5TwtXQC1gWhwiZnmiKfFrMnYY62MhYf",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.travel_rule_api_controller_update_vasp(
            did=did, pii_didkey=pii_didkey, request_options=request_options
        )
        return _response.data
