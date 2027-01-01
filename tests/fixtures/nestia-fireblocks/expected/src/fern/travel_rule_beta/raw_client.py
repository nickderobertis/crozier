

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
from ..errors.internal_server_error import InternalServerError
from ..types.travel_rule_address import TravelRuleAddress
from ..types.travel_rule_get_all_vas_ps_response import TravelRuleGetAllVasPsResponse
from ..types.travel_rule_ownership_proof import TravelRuleOwnershipProof
from ..types.travel_rule_pii_ivms import TravelRulePiiIvms
from ..types.travel_rule_transaction_blockchain_info import TravelRuleTransactionBlockchainInfo
from ..types.travel_rule_update_vasp_details import TravelRuleUpdateVaspDetails
from ..types.travel_rule_validate_transaction_response import TravelRuleValidateTransactionResponse
from ..types.travel_rule_vasp import TravelRuleVasp
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTravelRuleBetaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[TravelRuleValidateTransactionResponse]:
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
        HttpResponse[TravelRuleValidateTransactionResponse]
            Transaction validated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "screening/travel_rule/transaction/validate",
            method="POST",
            json={
                "transactionAsset": transaction_asset,
                "destination": destination,
                "transactionAmount": transaction_amount,
                "originatorVASPdid": originator_vas_pdid,
                "originatorEqualsBeneficiary": originator_equals_beneficiary,
                "travelRuleBehavior": travel_rule_behavior,
                "beneficiaryVASPdid": beneficiary_vas_pdid,
                "beneficiaryVASPname": beneficiary_vas_pname,
                "beneficiaryName": beneficiary_name,
                "beneficiaryAccountNumber": beneficiary_account_number,
                "beneficiaryAddress": convert_and_respect_annotation_metadata(
                    object_=beneficiary_address, annotation=TravelRuleAddress, direction="write"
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
                    TravelRuleValidateTransactionResponse,
                    parse_obj_as(
                        type_=TravelRuleValidateTransactionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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
    ) -> HttpResponse[TravelRuleValidateTransactionResponse]:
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
        HttpResponse[TravelRuleValidateTransactionResponse]
            Transaction validated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "screening/travel_rule/transaction/validate/full",
            method="POST",
            json={
                "transactionAsset": transaction_asset,
                "transactionAmount": transaction_amount,
                "originatorDid": originator_did,
                "beneficiaryDid": beneficiary_did,
                "originatorVASPdid": originator_vas_pdid,
                "beneficiaryVASPdid": beneficiary_vas_pdid,
                "beneficiaryVASPname": beneficiary_vas_pname,
                "transactionBlockchainInfo": convert_and_respect_annotation_metadata(
                    object_=transaction_blockchain_info,
                    annotation=TravelRuleTransactionBlockchainInfo,
                    direction="write",
                ),
                "originator": convert_and_respect_annotation_metadata(
                    object_=originator, annotation=TravelRulePiiIvms, direction="write"
                ),
                "beneficiary": convert_and_respect_annotation_metadata(
                    object_=beneficiary, annotation=TravelRulePiiIvms, direction="write"
                ),
                "encrypted": encrypted,
                "protocol": protocol,
                "notificationEmail": notification_email,
                "skipBeneficiaryDataValidation": skip_beneficiary_data_validation,
                "travelRuleBehavior": travel_rule_behavior,
                "originatorProof": convert_and_respect_annotation_metadata(
                    object_=originator_proof, annotation=TravelRuleOwnershipProof, direction="write"
                ),
                "beneficiaryProof": convert_and_respect_annotation_metadata(
                    object_=beneficiary_proof, annotation=TravelRuleOwnershipProof, direction="write"
                ),
                "pii": convert_and_respect_annotation_metadata(
                    object_=pii, annotation=TravelRulePiiIvms, direction="write"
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
                    TravelRuleValidateTransactionResponse,
                    parse_obj_as(
                        type_=TravelRuleValidateTransactionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def travel_rule_api_controller_find_vasp(
        self, did: str, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TravelRuleVasp]:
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
        HttpResponse[TravelRuleVasp]
            Transaction validated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"screening/travel_rule/vasp/{encode_path_param(did)}",
            method="GET",
            params={
                "fields": fields,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TravelRuleVasp,
                    parse_obj_as(
                        type_=TravelRuleVasp,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def travel_rule_api_controller_find_all_vasp(
        self,
        *,
        order: typing.Optional[str] = None,
        per_page: typing.Optional[float] = None,
        page: typing.Optional[float] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TravelRuleGetAllVasPsResponse]:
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
        HttpResponse[TravelRuleGetAllVasPsResponse]
            Get all VASPs
        """
        _response = self._client_wrapper.httpx_client.request(
            "screening/travel_rule/vasp",
            method="GET",
            params={
                "order": order,
                "per_page": per_page,
                "page": page,
                "fields": fields,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TravelRuleGetAllVasPsResponse,
                    parse_obj_as(
                        type_=TravelRuleGetAllVasPsResponse,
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

    def travel_rule_api_controller_update_vasp(
        self, *, did: str, pii_didkey: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TravelRuleUpdateVaspDetails]:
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
        HttpResponse[TravelRuleUpdateVaspDetails]
            VASP updated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "screeening/travel_rule/vasp/update",
            method="PUT",
            json={
                "did": did,
                "pii_didkey": pii_didkey,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TravelRuleUpdateVaspDetails,
                    parse_obj_as(
                        type_=TravelRuleUpdateVaspDetails,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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


class AsyncRawTravelRuleBetaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[TravelRuleValidateTransactionResponse]:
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
        AsyncHttpResponse[TravelRuleValidateTransactionResponse]
            Transaction validated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "screening/travel_rule/transaction/validate",
            method="POST",
            json={
                "transactionAsset": transaction_asset,
                "destination": destination,
                "transactionAmount": transaction_amount,
                "originatorVASPdid": originator_vas_pdid,
                "originatorEqualsBeneficiary": originator_equals_beneficiary,
                "travelRuleBehavior": travel_rule_behavior,
                "beneficiaryVASPdid": beneficiary_vas_pdid,
                "beneficiaryVASPname": beneficiary_vas_pname,
                "beneficiaryName": beneficiary_name,
                "beneficiaryAccountNumber": beneficiary_account_number,
                "beneficiaryAddress": convert_and_respect_annotation_metadata(
                    object_=beneficiary_address, annotation=TravelRuleAddress, direction="write"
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
                    TravelRuleValidateTransactionResponse,
                    parse_obj_as(
                        type_=TravelRuleValidateTransactionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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
    ) -> AsyncHttpResponse[TravelRuleValidateTransactionResponse]:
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
        AsyncHttpResponse[TravelRuleValidateTransactionResponse]
            Transaction validated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "screening/travel_rule/transaction/validate/full",
            method="POST",
            json={
                "transactionAsset": transaction_asset,
                "transactionAmount": transaction_amount,
                "originatorDid": originator_did,
                "beneficiaryDid": beneficiary_did,
                "originatorVASPdid": originator_vas_pdid,
                "beneficiaryVASPdid": beneficiary_vas_pdid,
                "beneficiaryVASPname": beneficiary_vas_pname,
                "transactionBlockchainInfo": convert_and_respect_annotation_metadata(
                    object_=transaction_blockchain_info,
                    annotation=TravelRuleTransactionBlockchainInfo,
                    direction="write",
                ),
                "originator": convert_and_respect_annotation_metadata(
                    object_=originator, annotation=TravelRulePiiIvms, direction="write"
                ),
                "beneficiary": convert_and_respect_annotation_metadata(
                    object_=beneficiary, annotation=TravelRulePiiIvms, direction="write"
                ),
                "encrypted": encrypted,
                "protocol": protocol,
                "notificationEmail": notification_email,
                "skipBeneficiaryDataValidation": skip_beneficiary_data_validation,
                "travelRuleBehavior": travel_rule_behavior,
                "originatorProof": convert_and_respect_annotation_metadata(
                    object_=originator_proof, annotation=TravelRuleOwnershipProof, direction="write"
                ),
                "beneficiaryProof": convert_and_respect_annotation_metadata(
                    object_=beneficiary_proof, annotation=TravelRuleOwnershipProof, direction="write"
                ),
                "pii": convert_and_respect_annotation_metadata(
                    object_=pii, annotation=TravelRulePiiIvms, direction="write"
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
                    TravelRuleValidateTransactionResponse,
                    parse_obj_as(
                        type_=TravelRuleValidateTransactionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def travel_rule_api_controller_find_vasp(
        self, did: str, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TravelRuleVasp]:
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
        AsyncHttpResponse[TravelRuleVasp]
            Transaction validated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"screening/travel_rule/vasp/{encode_path_param(did)}",
            method="GET",
            params={
                "fields": fields,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TravelRuleVasp,
                    parse_obj_as(
                        type_=TravelRuleVasp,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def travel_rule_api_controller_find_all_vasp(
        self,
        *,
        order: typing.Optional[str] = None,
        per_page: typing.Optional[float] = None,
        page: typing.Optional[float] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TravelRuleGetAllVasPsResponse]:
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
        AsyncHttpResponse[TravelRuleGetAllVasPsResponse]
            Get all VASPs
        """
        _response = await self._client_wrapper.httpx_client.request(
            "screening/travel_rule/vasp",
            method="GET",
            params={
                "order": order,
                "per_page": per_page,
                "page": page,
                "fields": fields,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TravelRuleGetAllVasPsResponse,
                    parse_obj_as(
                        type_=TravelRuleGetAllVasPsResponse,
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

    async def travel_rule_api_controller_update_vasp(
        self, *, did: str, pii_didkey: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TravelRuleUpdateVaspDetails]:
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
        AsyncHttpResponse[TravelRuleUpdateVaspDetails]
            VASP updated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "screeening/travel_rule/vasp/update",
            method="PUT",
            json={
                "did": did,
                "pii_didkey": pii_didkey,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TravelRuleUpdateVaspDetails,
                    parse_obj_as(
                        type_=TravelRuleUpdateVaspDetails,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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
