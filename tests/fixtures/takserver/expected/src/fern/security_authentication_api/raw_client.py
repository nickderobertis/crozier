

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.api_response_authentication_config_info import ApiResponseAuthenticationConfigInfo
from ..types.api_response_security_config_info import ApiResponseSecurityConfigInfo
from ..types.api_response_string import ApiResponseString
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSecurityAuthenticationApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_sec_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSecurityConfigInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSecurityConfigInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/security/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSecurityConfigInfo,
                    parse_obj_as(
                        type_=ApiResponseSecurityConfigInfo,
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

    def modify_sec_config(
        self,
        *,
        keystore_file: typing.Optional[str] = OMIT,
        truststore_file: typing.Optional[str] = OMIT,
        keystore_pass: typing.Optional[str] = OMIT,
        truststore_pass: typing.Optional[str] = OMIT,
        tls_version: typing.Optional[str] = OMIT,
        x509groups: typing.Optional[bool] = OMIT,
        x509add_anon: typing.Optional[bool] = OMIT,
        enable_enrollment: typing.Optional[bool] = OMIT,
        ca_type: typing.Optional[str] = OMIT,
        signing_keystore_file: typing.Optional[str] = OMIT,
        signing_keystore_pass: typing.Optional[str] = OMIT,
        validity_days: typing.Optional[int] = OMIT,
        msca_user_name: typing.Optional[str] = OMIT,
        msca_password: typing.Optional[str] = OMIT,
        msca_truststore: typing.Optional[str] = OMIT,
        msca_truststore_pass: typing.Optional[str] = OMIT,
        msca_template_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        keystore_file : typing.Optional[str]

        truststore_file : typing.Optional[str]

        keystore_pass : typing.Optional[str]

        truststore_pass : typing.Optional[str]

        tls_version : typing.Optional[str]

        x509groups : typing.Optional[bool]

        x509add_anon : typing.Optional[bool]

        enable_enrollment : typing.Optional[bool]

        ca_type : typing.Optional[str]

        signing_keystore_file : typing.Optional[str]

        signing_keystore_pass : typing.Optional[str]

        validity_days : typing.Optional[int]

        msca_user_name : typing.Optional[str]

        msca_password : typing.Optional[str]

        msca_truststore : typing.Optional[str]

        msca_truststore_pass : typing.Optional[str]

        msca_template_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/security/config",
            method="PUT",
            json={
                "keystoreFile": keystore_file,
                "truststoreFile": truststore_file,
                "keystorePass": keystore_pass,
                "truststorePass": truststore_pass,
                "tlsVersion": tls_version,
                "x509Groups": x509groups,
                "x509addAnon": x509add_anon,
                "enableEnrollment": enable_enrollment,
                "caType": ca_type,
                "signingKeystoreFile": signing_keystore_file,
                "signingKeystorePass": signing_keystore_pass,
                "validityDays": validity_days,
                "mscaUserName": msca_user_name,
                "mscaPassword": msca_password,
                "mscaTruststore": msca_truststore,
                "mscaTruststorePass": msca_truststore_pass,
                "mscaTemplateName": msca_template_name,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    def get_auth_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseAuthenticationConfigInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseAuthenticationConfigInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/authentication/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseAuthenticationConfigInfo,
                    parse_obj_as(
                        type_=ApiResponseAuthenticationConfigInfo,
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

    def test_auth_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/authentication/config",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    def modify_auth_config(
        self,
        *,
        url: typing.Optional[str] = OMIT,
        user_string: typing.Optional[str] = OMIT,
        update_interval: typing.Optional[int] = OMIT,
        group_prefix: typing.Optional[str] = OMIT,
        service_account_dn: typing.Optional[str] = OMIT,
        service_account_credential: typing.Optional[str] = OMIT,
        group_base_rdn: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        url : typing.Optional[str]

        user_string : typing.Optional[str]

        update_interval : typing.Optional[int]

        group_prefix : typing.Optional[str]

        service_account_dn : typing.Optional[str]

        service_account_credential : typing.Optional[str]

        group_base_rdn : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/authentication/config",
            method="PUT",
            json={
                "url": url,
                "userString": user_string,
                "updateInterval": update_interval,
                "groupPrefix": group_prefix,
                "serviceAccountDN": service_account_dn,
                "serviceAccountCredential": service_account_credential,
                "groupBaseRDN": group_base_rdn,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    def verify_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/security/verifyConfig",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    def is_secure(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/security/isSecure",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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


class AsyncRawSecurityAuthenticationApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_sec_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSecurityConfigInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSecurityConfigInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/security/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSecurityConfigInfo,
                    parse_obj_as(
                        type_=ApiResponseSecurityConfigInfo,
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

    async def modify_sec_config(
        self,
        *,
        keystore_file: typing.Optional[str] = OMIT,
        truststore_file: typing.Optional[str] = OMIT,
        keystore_pass: typing.Optional[str] = OMIT,
        truststore_pass: typing.Optional[str] = OMIT,
        tls_version: typing.Optional[str] = OMIT,
        x509groups: typing.Optional[bool] = OMIT,
        x509add_anon: typing.Optional[bool] = OMIT,
        enable_enrollment: typing.Optional[bool] = OMIT,
        ca_type: typing.Optional[str] = OMIT,
        signing_keystore_file: typing.Optional[str] = OMIT,
        signing_keystore_pass: typing.Optional[str] = OMIT,
        validity_days: typing.Optional[int] = OMIT,
        msca_user_name: typing.Optional[str] = OMIT,
        msca_password: typing.Optional[str] = OMIT,
        msca_truststore: typing.Optional[str] = OMIT,
        msca_truststore_pass: typing.Optional[str] = OMIT,
        msca_template_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        keystore_file : typing.Optional[str]

        truststore_file : typing.Optional[str]

        keystore_pass : typing.Optional[str]

        truststore_pass : typing.Optional[str]

        tls_version : typing.Optional[str]

        x509groups : typing.Optional[bool]

        x509add_anon : typing.Optional[bool]

        enable_enrollment : typing.Optional[bool]

        ca_type : typing.Optional[str]

        signing_keystore_file : typing.Optional[str]

        signing_keystore_pass : typing.Optional[str]

        validity_days : typing.Optional[int]

        msca_user_name : typing.Optional[str]

        msca_password : typing.Optional[str]

        msca_truststore : typing.Optional[str]

        msca_truststore_pass : typing.Optional[str]

        msca_template_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/security/config",
            method="PUT",
            json={
                "keystoreFile": keystore_file,
                "truststoreFile": truststore_file,
                "keystorePass": keystore_pass,
                "truststorePass": truststore_pass,
                "tlsVersion": tls_version,
                "x509Groups": x509groups,
                "x509addAnon": x509add_anon,
                "enableEnrollment": enable_enrollment,
                "caType": ca_type,
                "signingKeystoreFile": signing_keystore_file,
                "signingKeystorePass": signing_keystore_pass,
                "validityDays": validity_days,
                "mscaUserName": msca_user_name,
                "mscaPassword": msca_password,
                "mscaTruststore": msca_truststore,
                "mscaTruststorePass": msca_truststore_pass,
                "mscaTemplateName": msca_template_name,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    async def get_auth_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseAuthenticationConfigInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseAuthenticationConfigInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/authentication/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseAuthenticationConfigInfo,
                    parse_obj_as(
                        type_=ApiResponseAuthenticationConfigInfo,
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

    async def test_auth_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/authentication/config",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    async def modify_auth_config(
        self,
        *,
        url: typing.Optional[str] = OMIT,
        user_string: typing.Optional[str] = OMIT,
        update_interval: typing.Optional[int] = OMIT,
        group_prefix: typing.Optional[str] = OMIT,
        service_account_dn: typing.Optional[str] = OMIT,
        service_account_credential: typing.Optional[str] = OMIT,
        group_base_rdn: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        url : typing.Optional[str]

        user_string : typing.Optional[str]

        update_interval : typing.Optional[int]

        group_prefix : typing.Optional[str]

        service_account_dn : typing.Optional[str]

        service_account_credential : typing.Optional[str]

        group_base_rdn : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/authentication/config",
            method="PUT",
            json={
                "url": url,
                "userString": user_string,
                "updateInterval": update_interval,
                "groupPrefix": group_prefix,
                "serviceAccountDN": service_account_dn,
                "serviceAccountCredential": service_account_credential,
                "groupBaseRDN": group_base_rdn,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    async def verify_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/security/verifyConfig",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    async def is_secure(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/security/isSecure",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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
