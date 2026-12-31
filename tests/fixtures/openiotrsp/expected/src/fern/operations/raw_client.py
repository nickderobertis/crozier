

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
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..types.eim_configuration import EimConfiguration
from ..types.enqueue_response import EnqueueResponse
from ..types.error import Error
from ..types.initial_eim_association import InitialEimAssociation
from ..types.operation_result_response import OperationResultResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOperationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def trigger_profile_download(
        self,
        *,
        eid: typing.Optional[str] = OMIT,
        eids: typing.Optional[typing.Sequence[str]] = OMIT,
        activation_code: typing.Optional[str] = OMIT,
        smdp_address: typing.Optional[str] = OMIT,
        matching_id: typing.Optional[str] = OMIT,
        default_smdp: typing.Optional[bool] = OMIT,
        smds_address: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EnqueueResponse]:
        """
        Queues one profile download trigger per target EID and returns the operation ids immediately.

        Parameters
        ----------
        eid : typing.Optional[str]

        eids : typing.Optional[typing.Sequence[str]]

        activation_code : typing.Optional[str]

        smdp_address : typing.Optional[str]

        matching_id : typing.Optional[str]

        default_smdp : typing.Optional[bool]

        smds_address : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operations queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            "profile-downloads",
            method="POST",
            json={
                "eid": eid,
                "eids": eids,
                "activationCode": activation_code,
                "smdpAddress": smdp_address,
                "matchingId": matching_id,
                "defaultSmdp": default_smdp,
                "smdsAddress": smds_address,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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

    def enable_profile(
        self,
        eid: str,
        iccid: str,
        *,
        rollback: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EnqueueResponse]:
        """
        Builds a signed PSMO enable package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        rollback : typing.Optional[bool]
            Sets the SGP.32 PSMO enable rollback flag for this operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/{encode_path_param(iccid)}/enable",
            method="POST",
            json={
                "rollback": rollback,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def disable_profile(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnqueueResponse]:
        """
        Builds a signed PSMO disable package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/{encode_path_param(iccid)}/disable",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def set_fallback_attribute(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnqueueResponse]:
        """
        Marks the requested profile as the fallback profile. Fallback execution itself remains an IPA-to-eUICC ES10b operation.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/{encode_path_param(iccid)}/fallback",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def unset_fallback_attribute(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/fallback",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def delete_profile(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnqueueResponse]:
        """
        Builds a signed PSMO delete package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/{encode_path_param(iccid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def list_profile_info(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnqueueResponse]:
        """
        Requests the eUICC profile inventory. A successful result refreshes the eIM persisted profile view.

        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/list",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def get_rat(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/get-rat",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def configure_immediate_enable(
        self,
        eid: str,
        *,
        immediate_enable_flag: typing.Optional[bool] = OMIT,
        default_smdp_oid: typing.Optional[str] = OMIT,
        default_smdp_address: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        immediate_enable_flag : typing.Optional[bool]

        default_smdp_oid : typing.Optional[str]
            Dotted decimal OBJECT IDENTIFIER for the default SM-DP+.

        default_smdp_address : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/immediate-enable",
            method="POST",
            json={
                "immediateEnableFlag": immediate_enable_flag,
                "defaultSmdpOid": default_smdp_oid,
                "defaultSmdpAddress": default_smdp_address,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def set_default_dp_address(
        self, eid: str, *, default_dp_address: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        default_dp_address : str
            Default SM-DP+ address as an FQDN.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/default-dp-address",
            method="POST",
            json={
                "defaultDpAddress": default_dp_address,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def create_initial_eim_configuration(
        self,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EimConfiguration]:
        """
        Builds and stores provisioning-ready EimConfigurationData for ES10b AddInitialEim. The eIM does not orchestrate AddInitialEim itself. OpenIoTRSP requires eimFqdn on this path so the provisioned eUICC has a reachable eIM address.

        Parameters
        ----------
        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EimConfiguration]
            Initial eIM configuration data.
        """
        _response = self._client_wrapper.httpx_client.request(
            "eims/initial-configuration",
            method="POST",
            json={
                "eimId": eim_id,
                "eimFqdn": eim_fqdn,
                "eimIdType": eim_id_type,
                "counterValue": counter_value,
                "associationToken": association_token,
                "eimPublicKeyDataBase64": eim_public_key_data_base64,
                "eimCertificateBase64": eim_certificate_base64,
                "euiccCiPKIdBase64": euicc_ci_pk_id_base64,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EimConfiguration,
                    parse_obj_as(
                        type_=EimConfiguration,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def add_eim(
        self,
        eid: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EnqueueResponse]:
        """
        Builds a signed ECO addEim package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/eims",
            method="POST",
            json={
                "eimId": eim_id,
                "eimFqdn": eim_fqdn,
                "eimIdType": eim_id_type,
                "counterValue": counter_value,
                "associationToken": association_token,
                "eimPublicKeyDataBase64": eim_public_key_data_base64,
                "eimCertificateBase64": eim_certificate_base64,
                "euiccCiPKIdBase64": euicc_ci_pk_id_base64,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def record_initial_eim_association(
        self,
        eid: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InitialEimAssociation]:
        """
        Stores the Associated eIM state and association token returned by the IPA/eUICC AddInitialEim flow. This endpoint records the result; it does not send ES10b AddInitialEim.

        Parameters
        ----------
        eid : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InitialEimAssociation]
            Initial association recorded.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/eims/initial-association",
            method="POST",
            json={
                "eimId": eim_id,
                "eimFqdn": eim_fqdn,
                "eimIdType": eim_id_type,
                "counterValue": counter_value,
                "associationToken": association_token,
                "eimPublicKeyDataBase64": eim_public_key_data_base64,
                "eimCertificateBase64": eim_certificate_base64,
                "euiccCiPKIdBase64": euicc_ci_pk_id_base64,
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
                    InitialEimAssociation,
                    parse_obj_as(
                        type_=InitialEimAssociation,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def update_eim(
        self,
        eid: str,
        eim_id_: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        eim_id_ : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/eims/{encode_path_param(eim_id_)}",
            method="PUT",
            json={
                "eimId": eim_id,
                "eimFqdn": eim_fqdn,
                "eimIdType": eim_id_type,
                "counterValue": counter_value,
                "associationToken": association_token,
                "eimPublicKeyDataBase64": eim_public_key_data_base64,
                "eimCertificateBase64": eim_certificate_base64,
                "euiccCiPKIdBase64": euicc_ci_pk_id_base64,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def delete_eim(
        self, eid: str, eim_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        eim_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/eims/{encode_path_param(eim_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def list_eim(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/eims/list",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    def get_operation_result(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OperationResultResponse]:
        """
        Returns operation metadata and, once complete, the stored protocol result payload.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OperationResultResponse]
            Operation status and optional result.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationResultResponse,
                    parse_obj_as(
                        type_=OperationResultResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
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


class AsyncRawOperationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def trigger_profile_download(
        self,
        *,
        eid: typing.Optional[str] = OMIT,
        eids: typing.Optional[typing.Sequence[str]] = OMIT,
        activation_code: typing.Optional[str] = OMIT,
        smdp_address: typing.Optional[str] = OMIT,
        matching_id: typing.Optional[str] = OMIT,
        default_smdp: typing.Optional[bool] = OMIT,
        smds_address: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Queues one profile download trigger per target EID and returns the operation ids immediately.

        Parameters
        ----------
        eid : typing.Optional[str]

        eids : typing.Optional[typing.Sequence[str]]

        activation_code : typing.Optional[str]

        smdp_address : typing.Optional[str]

        matching_id : typing.Optional[str]

        default_smdp : typing.Optional[bool]

        smds_address : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operations queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "profile-downloads",
            method="POST",
            json={
                "eid": eid,
                "eids": eids,
                "activationCode": activation_code,
                "smdpAddress": smdp_address,
                "matchingId": matching_id,
                "defaultSmdp": default_smdp,
                "smdsAddress": smds_address,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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

    async def enable_profile(
        self,
        eid: str,
        iccid: str,
        *,
        rollback: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Builds a signed PSMO enable package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        rollback : typing.Optional[bool]
            Sets the SGP.32 PSMO enable rollback flag for this operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/{encode_path_param(iccid)}/enable",
            method="POST",
            json={
                "rollback": rollback,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def disable_profile(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Builds a signed PSMO disable package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/{encode_path_param(iccid)}/disable",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def set_fallback_attribute(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Marks the requested profile as the fallback profile. Fallback execution itself remains an IPA-to-eUICC ES10b operation.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/{encode_path_param(iccid)}/fallback",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def unset_fallback_attribute(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/fallback",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def delete_profile(
        self, eid: str, iccid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Builds a signed PSMO delete package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        iccid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/{encode_path_param(iccid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def list_profile_info(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Requests the eUICC profile inventory. A successful result refreshes the eIM persisted profile view.

        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/list",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def get_rat(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/get-rat",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def configure_immediate_enable(
        self,
        eid: str,
        *,
        immediate_enable_flag: typing.Optional[bool] = OMIT,
        default_smdp_oid: typing.Optional[str] = OMIT,
        default_smdp_address: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        immediate_enable_flag : typing.Optional[bool]

        default_smdp_oid : typing.Optional[str]
            Dotted decimal OBJECT IDENTIFIER for the default SM-DP+.

        default_smdp_address : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/immediate-enable",
            method="POST",
            json={
                "immediateEnableFlag": immediate_enable_flag,
                "defaultSmdpOid": default_smdp_oid,
                "defaultSmdpAddress": default_smdp_address,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def set_default_dp_address(
        self, eid: str, *, default_dp_address: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        default_dp_address : str
            Default SM-DP+ address as an FQDN.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/profiles/default-dp-address",
            method="POST",
            json={
                "defaultDpAddress": default_dp_address,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def create_initial_eim_configuration(
        self,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EimConfiguration]:
        """
        Builds and stores provisioning-ready EimConfigurationData for ES10b AddInitialEim. The eIM does not orchestrate AddInitialEim itself. OpenIoTRSP requires eimFqdn on this path so the provisioned eUICC has a reachable eIM address.

        Parameters
        ----------
        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EimConfiguration]
            Initial eIM configuration data.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "eims/initial-configuration",
            method="POST",
            json={
                "eimId": eim_id,
                "eimFqdn": eim_fqdn,
                "eimIdType": eim_id_type,
                "counterValue": counter_value,
                "associationToken": association_token,
                "eimPublicKeyDataBase64": eim_public_key_data_base64,
                "eimCertificateBase64": eim_certificate_base64,
                "euiccCiPKIdBase64": euicc_ci_pk_id_base64,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EimConfiguration,
                    parse_obj_as(
                        type_=EimConfiguration,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def add_eim(
        self,
        eid: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Builds a signed ECO addEim package and queues it for the target device IPA.

        Parameters
        ----------
        eid : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/eims",
            method="POST",
            json={
                "eimId": eim_id,
                "eimFqdn": eim_fqdn,
                "eimIdType": eim_id_type,
                "counterValue": counter_value,
                "associationToken": association_token,
                "eimPublicKeyDataBase64": eim_public_key_data_base64,
                "eimCertificateBase64": eim_certificate_base64,
                "euiccCiPKIdBase64": euicc_ci_pk_id_base64,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def record_initial_eim_association(
        self,
        eid: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InitialEimAssociation]:
        """
        Stores the Associated eIM state and association token returned by the IPA/eUICC AddInitialEim flow. This endpoint records the result; it does not send ES10b AddInitialEim.

        Parameters
        ----------
        eid : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InitialEimAssociation]
            Initial association recorded.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/eims/initial-association",
            method="POST",
            json={
                "eimId": eim_id,
                "eimFqdn": eim_fqdn,
                "eimIdType": eim_id_type,
                "counterValue": counter_value,
                "associationToken": association_token,
                "eimPublicKeyDataBase64": eim_public_key_data_base64,
                "eimCertificateBase64": eim_certificate_base64,
                "euiccCiPKIdBase64": euicc_ci_pk_id_base64,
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
                    InitialEimAssociation,
                    parse_obj_as(
                        type_=InitialEimAssociation,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def update_eim(
        self,
        eid: str,
        eim_id_: str,
        *,
        eim_id: typing.Optional[str] = OMIT,
        eim_fqdn: typing.Optional[str] = OMIT,
        eim_id_type: typing.Optional[int] = OMIT,
        counter_value: typing.Optional[int] = OMIT,
        association_token: typing.Optional[int] = OMIT,
        eim_public_key_data_base64: typing.Optional[str] = OMIT,
        eim_certificate_base64: typing.Optional[str] = OMIT,
        euicc_ci_pk_id_base64: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        eim_id_ : str

        eim_id : typing.Optional[str]
            Defaults to the configured server eIM ID for addEim when omitted.

        eim_fqdn : typing.Optional[str]
            FQDN of the eIM or intermediate server. Required for initial provisioning.

        eim_id_type : typing.Optional[int]

        counter_value : typing.Optional[int]

        association_token : typing.Optional[int]

        eim_public_key_data_base64 : typing.Optional[str]
            X.509 SubjectPublicKeyInfo DER. If omitted for this eIM, the configured signer public key is used.

        eim_certificate_base64 : typing.Optional[str]
            X.509 certificate DER. Mutually exclusive with eimPublicKeyDataBase64.

        euicc_ci_pk_id_base64 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/eims/{encode_path_param(eim_id_)}",
            method="PUT",
            json={
                "eimId": eim_id,
                "eimFqdn": eim_fqdn,
                "eimIdType": eim_id_type,
                "counterValue": counter_value,
                "associationToken": association_token,
                "eimPublicKeyDataBase64": eim_public_key_data_base64,
                "eimCertificateBase64": eim_certificate_base64,
                "euiccCiPKIdBase64": euicc_ci_pk_id_base64,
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
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def delete_eim(
        self, eid: str, eim_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        eim_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/eims/{encode_path_param(eim_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def list_eim(
        self, eid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EnqueueResponse]:
        """
        Parameters
        ----------
        eid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnqueueResponse]
            Operation queued.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"devices/{encode_path_param(eid)}/eims/list",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EnqueueResponse,
                    parse_obj_as(
                        type_=EnqueueResponse,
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
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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

    async def get_operation_result(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OperationResultResponse]:
        """
        Returns operation metadata and, once complete, the stored protocol result payload.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OperationResultResponse]
            Operation status and optional result.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OperationResultResponse,
                    parse_obj_as(
                        type_=OperationResultResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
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
