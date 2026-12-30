

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_authentication_config_info import ApiResponseAuthenticationConfigInfo
from ..types.api_response_security_config_info import ApiResponseSecurityConfigInfo
from ..types.api_response_string import ApiResponseString
from .raw_client import AsyncRawSecurityAuthenticationApiClient, RawSecurityAuthenticationApiClient


OMIT = typing.cast(typing.Any, ...)


class SecurityAuthenticationApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSecurityAuthenticationApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSecurityAuthenticationApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSecurityAuthenticationApiClient
        """
        return self._raw_client

    def get_sec_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSecurityConfigInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSecurityConfigInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.security_authentication_api.get_sec_config()
        """
        _response = self._raw_client.get_sec_config(request_options=request_options)
        return _response.data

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
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.security_authentication_api.modify_sec_config()
        """
        _response = self._raw_client.modify_sec_config(
            keystore_file=keystore_file,
            truststore_file=truststore_file,
            keystore_pass=keystore_pass,
            truststore_pass=truststore_pass,
            tls_version=tls_version,
            x509groups=x509groups,
            x509add_anon=x509add_anon,
            enable_enrollment=enable_enrollment,
            ca_type=ca_type,
            signing_keystore_file=signing_keystore_file,
            signing_keystore_pass=signing_keystore_pass,
            validity_days=validity_days,
            msca_user_name=msca_user_name,
            msca_password=msca_password,
            msca_truststore=msca_truststore,
            msca_truststore_pass=msca_truststore_pass,
            msca_template_name=msca_template_name,
            request_options=request_options,
        )
        return _response.data

    def get_auth_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseAuthenticationConfigInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseAuthenticationConfigInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.security_authentication_api.get_auth_config()
        """
        _response = self._raw_client.get_auth_config(request_options=request_options)
        return _response.data

    def test_auth_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.security_authentication_api.test_auth_config()
        """
        _response = self._raw_client.test_auth_config(request_options=request_options)
        return _response.data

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
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.security_authentication_api.modify_auth_config()
        """
        _response = self._raw_client.modify_auth_config(
            url=url,
            user_string=user_string,
            update_interval=update_interval,
            group_prefix=group_prefix,
            service_account_dn=service_account_dn,
            service_account_credential=service_account_credential,
            group_base_rdn=group_base_rdn,
            request_options=request_options,
        )
        return _response.data

    def verify_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.security_authentication_api.verify_config()
        """
        _response = self._raw_client.verify_config(request_options=request_options)
        return _response.data

    def is_secure(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.security_authentication_api.is_secure()
        """
        _response = self._raw_client.is_secure(request_options=request_options)
        return _response.data


class AsyncSecurityAuthenticationApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSecurityAuthenticationApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSecurityAuthenticationApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSecurityAuthenticationApiClient
        """
        return self._raw_client

    async def get_sec_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSecurityConfigInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSecurityConfigInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.security_authentication_api.get_sec_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sec_config(request_options=request_options)
        return _response.data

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
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.security_authentication_api.modify_sec_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_sec_config(
            keystore_file=keystore_file,
            truststore_file=truststore_file,
            keystore_pass=keystore_pass,
            truststore_pass=truststore_pass,
            tls_version=tls_version,
            x509groups=x509groups,
            x509add_anon=x509add_anon,
            enable_enrollment=enable_enrollment,
            ca_type=ca_type,
            signing_keystore_file=signing_keystore_file,
            signing_keystore_pass=signing_keystore_pass,
            validity_days=validity_days,
            msca_user_name=msca_user_name,
            msca_password=msca_password,
            msca_truststore=msca_truststore,
            msca_truststore_pass=msca_truststore_pass,
            msca_template_name=msca_template_name,
            request_options=request_options,
        )
        return _response.data

    async def get_auth_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseAuthenticationConfigInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseAuthenticationConfigInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.security_authentication_api.get_auth_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_auth_config(request_options=request_options)
        return _response.data

    async def test_auth_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.security_authentication_api.test_auth_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.test_auth_config(request_options=request_options)
        return _response.data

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
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.security_authentication_api.modify_auth_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_auth_config(
            url=url,
            user_string=user_string,
            update_interval=update_interval,
            group_prefix=group_prefix,
            service_account_dn=service_account_dn,
            service_account_credential=service_account_credential,
            group_base_rdn=group_base_rdn,
            request_options=request_options,
        )
        return _response.data

    async def verify_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.security_authentication_api.verify_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_config(request_options=request_options)
        return _response.data

    async def is_secure(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.security_authentication_api.is_secure()


        asyncio.run(main())
        """
        _response = await self._raw_client.is_secure(request_options=request_options)
        return _response.data
