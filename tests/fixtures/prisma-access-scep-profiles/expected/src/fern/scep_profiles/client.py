

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.scep_profiles import ScepProfiles
from ..types.scep_profiles_algorithm import ScepProfilesAlgorithm
from ..types.scep_profiles_certificate_attributes import ScepProfilesCertificateAttributes
from ..types.scep_profiles_scep_challenge import ScepProfilesScepChallenge
from .raw_client import AsyncRawScepProfilesClient, RawScepProfilesClient
from .types.get_sse_config_v1scep_profiles_request_folder import GetSseConfigV1ScepProfilesRequestFolder
from .types.get_sse_config_v1scep_profiles_response import GetSseConfigV1ScepProfilesResponse
from .types.post_sse_config_v1scep_profiles_request_type import PostSseConfigV1ScepProfilesRequestType


OMIT = typing.cast(typing.Any, ...)


class ScepProfilesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawScepProfilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawScepProfilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawScepProfilesClient
        """
        return self._raw_client

    def get_sse_config_v1scep_profiles(
        self,
        *,
        folder: GetSseConfigV1ScepProfilesRequestFolder,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSseConfigV1ScepProfilesResponse:
        """
        List all SCEP profiles.

        Parameters
        ----------
        folder : GetSseConfigV1ScepProfilesRequestFolder
            The folder on which you want to perform this operation.

        limit : typing.Optional[float]
            The maximum number of result objects to return per page.

        offset : typing.Optional[float]
            The offset of the result entry.

        name : typing.Optional[str]
            The name of the entry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSseConfigV1ScepProfilesResponse
            List of SCEP profiles

        Examples
        --------
        from fern.scep_profiles import GetSseConfigV1ScepProfilesRequestFolder

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.scep_profiles.get_sse_config_v1scep_profiles(
            folder=GetSseConfigV1ScepProfilesRequestFolder.SHARED,
        )
        """
        _response = self._raw_client.get_sse_config_v1scep_profiles(
            folder=folder, limit=limit, offset=offset, name=name, request_options=request_options
        )
        return _response.data

    def post_sse_config_v1scep_profiles(
        self,
        *,
        type: PostSseConfigV1ScepProfilesRequestType,
        ca_identity_name: str,
        digest: str,
        name: str,
        scep_url: str,
        algorithm: typing.Optional[ScepProfilesAlgorithm] = OMIT,
        certificate_attributes: typing.Optional[ScepProfilesCertificateAttributes] = OMIT,
        fingerprint: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        scep_ca_cert: typing.Optional[str] = OMIT,
        scep_challenge: typing.Optional[ScepProfilesScepChallenge] = OMIT,
        scep_client_cert: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        use_as_digital_signature: typing.Optional[bool] = OMIT,
        use_for_key_encipherment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create an SCEP profile.

        Parameters
        ----------
        type : PostSseConfigV1ScepProfilesRequestType
            The type of the schema node

        ca_identity_name : str

        digest : str

        name : str
            alphanumeric string [ 0-9a-zA-Z._-]

        scep_url : str

        algorithm : typing.Optional[ScepProfilesAlgorithm]

        certificate_attributes : typing.Optional[ScepProfilesCertificateAttributes]

        fingerprint : typing.Optional[str]

        id : typing.Optional[str]
            uuid of the resource

        scep_ca_cert : typing.Optional[str]

        scep_challenge : typing.Optional[ScepProfilesScepChallenge]

        scep_client_cert : typing.Optional[str]

        subject : typing.Optional[str]

        use_as_digital_signature : typing.Optional[bool]

        use_for_key_encipherment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.scep_profiles import PostSseConfigV1ScepProfilesRequestType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.scep_profiles.post_sse_config_v1scep_profiles(
            type=PostSseConfigV1ScepProfilesRequestType.CLOUD,
            ca_identity_name="ca_identity_name",
            digest="digest",
            name="name",
            scep_url="scep_url",
        )
        """
        _response = self._raw_client.post_sse_config_v1scep_profiles(
            type=type,
            ca_identity_name=ca_identity_name,
            digest=digest,
            name=name,
            scep_url=scep_url,
            algorithm=algorithm,
            certificate_attributes=certificate_attributes,
            fingerprint=fingerprint,
            id=id,
            scep_ca_cert=scep_ca_cert,
            scep_challenge=scep_challenge,
            scep_client_cert=scep_client_cert,
            subject=subject,
            use_as_digital_signature=use_as_digital_signature,
            use_for_key_encipherment=use_for_key_encipherment,
            request_options=request_options,
        )
        return _response.data

    def get_sse_config_v1scep_profiles_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ScepProfiles]:
        """
        Get an SCEP profile.

        Parameters
        ----------
        id : str
            The resource's unique identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ScepProfiles]
            Get the scep profile by id.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.scep_profiles.get_sse_config_v1scep_profiles_id(
            id="id",
        )
        """
        _response = self._raw_client.get_sse_config_v1scep_profiles_id(id, request_options=request_options)
        return _response.data

    def put_sse_config_v1scep_profiles_id(
        self,
        id_: str,
        *,
        ca_identity_name: str,
        digest: str,
        name: str,
        scep_url: str,
        algorithm: typing.Optional[ScepProfilesAlgorithm] = OMIT,
        certificate_attributes: typing.Optional[ScepProfilesCertificateAttributes] = OMIT,
        fingerprint: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        scep_ca_cert: typing.Optional[str] = OMIT,
        scep_challenge: typing.Optional[ScepProfilesScepChallenge] = OMIT,
        scep_client_cert: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        use_as_digital_signature: typing.Optional[bool] = OMIT,
        use_for_key_encipherment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Modify a SCEP profile.

        Parameters
        ----------
        id_ : str
            The resource's unique identifier.

        ca_identity_name : str

        digest : str

        name : str
            alphanumeric string [ 0-9a-zA-Z._-]

        scep_url : str

        algorithm : typing.Optional[ScepProfilesAlgorithm]

        certificate_attributes : typing.Optional[ScepProfilesCertificateAttributes]

        fingerprint : typing.Optional[str]

        id : typing.Optional[str]
            uuid of the resource

        scep_ca_cert : typing.Optional[str]

        scep_challenge : typing.Optional[ScepProfilesScepChallenge]

        scep_client_cert : typing.Optional[str]

        subject : typing.Optional[str]

        use_as_digital_signature : typing.Optional[bool]

        use_for_key_encipherment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.scep_profiles.put_sse_config_v1scep_profiles_id(
            id_="id",
            ca_identity_name="ca_identity_name",
            digest="digest",
            name="name",
            scep_url="scep_url",
        )
        """
        _response = self._raw_client.put_sse_config_v1scep_profiles_id(
            id_,
            ca_identity_name=ca_identity_name,
            digest=digest,
            name=name,
            scep_url=scep_url,
            algorithm=algorithm,
            certificate_attributes=certificate_attributes,
            fingerprint=fingerprint,
            id=id,
            scep_ca_cert=scep_ca_cert,
            scep_challenge=scep_challenge,
            scep_client_cert=scep_client_cert,
            subject=subject,
            use_as_digital_signature=use_as_digital_signature,
            use_for_key_encipherment=use_for_key_encipherment,
            request_options=request_options,
        )
        return _response.data

    def delete_sse_config_v1scep_profiles_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a SCEP profile.

        Parameters
        ----------
        id : str
            The resource's unique identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.scep_profiles.delete_sse_config_v1scep_profiles_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_sse_config_v1scep_profiles_id(id, request_options=request_options)
        return _response.data


class AsyncScepProfilesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawScepProfilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawScepProfilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawScepProfilesClient
        """
        return self._raw_client

    async def get_sse_config_v1scep_profiles(
        self,
        *,
        folder: GetSseConfigV1ScepProfilesRequestFolder,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSseConfigV1ScepProfilesResponse:
        """
        List all SCEP profiles.

        Parameters
        ----------
        folder : GetSseConfigV1ScepProfilesRequestFolder
            The folder on which you want to perform this operation.

        limit : typing.Optional[float]
            The maximum number of result objects to return per page.

        offset : typing.Optional[float]
            The offset of the result entry.

        name : typing.Optional[str]
            The name of the entry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSseConfigV1ScepProfilesResponse
            List of SCEP profiles

        Examples
        --------
        import asyncio

        from fern.scep_profiles import GetSseConfigV1ScepProfilesRequestFolder

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.scep_profiles.get_sse_config_v1scep_profiles(
                folder=GetSseConfigV1ScepProfilesRequestFolder.SHARED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sse_config_v1scep_profiles(
            folder=folder, limit=limit, offset=offset, name=name, request_options=request_options
        )
        return _response.data

    async def post_sse_config_v1scep_profiles(
        self,
        *,
        type: PostSseConfigV1ScepProfilesRequestType,
        ca_identity_name: str,
        digest: str,
        name: str,
        scep_url: str,
        algorithm: typing.Optional[ScepProfilesAlgorithm] = OMIT,
        certificate_attributes: typing.Optional[ScepProfilesCertificateAttributes] = OMIT,
        fingerprint: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        scep_ca_cert: typing.Optional[str] = OMIT,
        scep_challenge: typing.Optional[ScepProfilesScepChallenge] = OMIT,
        scep_client_cert: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        use_as_digital_signature: typing.Optional[bool] = OMIT,
        use_for_key_encipherment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create an SCEP profile.

        Parameters
        ----------
        type : PostSseConfigV1ScepProfilesRequestType
            The type of the schema node

        ca_identity_name : str

        digest : str

        name : str
            alphanumeric string [ 0-9a-zA-Z._-]

        scep_url : str

        algorithm : typing.Optional[ScepProfilesAlgorithm]

        certificate_attributes : typing.Optional[ScepProfilesCertificateAttributes]

        fingerprint : typing.Optional[str]

        id : typing.Optional[str]
            uuid of the resource

        scep_ca_cert : typing.Optional[str]

        scep_challenge : typing.Optional[ScepProfilesScepChallenge]

        scep_client_cert : typing.Optional[str]

        subject : typing.Optional[str]

        use_as_digital_signature : typing.Optional[bool]

        use_for_key_encipherment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.scep_profiles import PostSseConfigV1ScepProfilesRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.scep_profiles.post_sse_config_v1scep_profiles(
                type=PostSseConfigV1ScepProfilesRequestType.CLOUD,
                ca_identity_name="ca_identity_name",
                digest="digest",
                name="name",
                scep_url="scep_url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_sse_config_v1scep_profiles(
            type=type,
            ca_identity_name=ca_identity_name,
            digest=digest,
            name=name,
            scep_url=scep_url,
            algorithm=algorithm,
            certificate_attributes=certificate_attributes,
            fingerprint=fingerprint,
            id=id,
            scep_ca_cert=scep_ca_cert,
            scep_challenge=scep_challenge,
            scep_client_cert=scep_client_cert,
            subject=subject,
            use_as_digital_signature=use_as_digital_signature,
            use_for_key_encipherment=use_for_key_encipherment,
            request_options=request_options,
        )
        return _response.data

    async def get_sse_config_v1scep_profiles_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ScepProfiles]:
        """
        Get an SCEP profile.

        Parameters
        ----------
        id : str
            The resource's unique identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ScepProfiles]
            Get the scep profile by id.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.scep_profiles.get_sse_config_v1scep_profiles_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sse_config_v1scep_profiles_id(id, request_options=request_options)
        return _response.data

    async def put_sse_config_v1scep_profiles_id(
        self,
        id_: str,
        *,
        ca_identity_name: str,
        digest: str,
        name: str,
        scep_url: str,
        algorithm: typing.Optional[ScepProfilesAlgorithm] = OMIT,
        certificate_attributes: typing.Optional[ScepProfilesCertificateAttributes] = OMIT,
        fingerprint: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        scep_ca_cert: typing.Optional[str] = OMIT,
        scep_challenge: typing.Optional[ScepProfilesScepChallenge] = OMIT,
        scep_client_cert: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        use_as_digital_signature: typing.Optional[bool] = OMIT,
        use_for_key_encipherment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Modify a SCEP profile.

        Parameters
        ----------
        id_ : str
            The resource's unique identifier.

        ca_identity_name : str

        digest : str

        name : str
            alphanumeric string [ 0-9a-zA-Z._-]

        scep_url : str

        algorithm : typing.Optional[ScepProfilesAlgorithm]

        certificate_attributes : typing.Optional[ScepProfilesCertificateAttributes]

        fingerprint : typing.Optional[str]

        id : typing.Optional[str]
            uuid of the resource

        scep_ca_cert : typing.Optional[str]

        scep_challenge : typing.Optional[ScepProfilesScepChallenge]

        scep_client_cert : typing.Optional[str]

        subject : typing.Optional[str]

        use_as_digital_signature : typing.Optional[bool]

        use_for_key_encipherment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.scep_profiles.put_sse_config_v1scep_profiles_id(
                id_="id",
                ca_identity_name="ca_identity_name",
                digest="digest",
                name="name",
                scep_url="scep_url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_sse_config_v1scep_profiles_id(
            id_,
            ca_identity_name=ca_identity_name,
            digest=digest,
            name=name,
            scep_url=scep_url,
            algorithm=algorithm,
            certificate_attributes=certificate_attributes,
            fingerprint=fingerprint,
            id=id,
            scep_ca_cert=scep_ca_cert,
            scep_challenge=scep_challenge,
            scep_client_cert=scep_client_cert,
            subject=subject,
            use_as_digital_signature=use_as_digital_signature,
            use_for_key_encipherment=use_for_key_encipherment,
            request_options=request_options,
        )
        return _response.data

    async def delete_sse_config_v1scep_profiles_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a SCEP profile.

        Parameters
        ----------
        id : str
            The resource's unique identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.scep_profiles.delete_sse_config_v1scep_profiles_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_sse_config_v1scep_profiles_id(id, request_options=request_options)
        return _response.data
