

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.partial_type_class import PartialTypeClass
from ..types.proof_document import ProofDocument
from ..types.signed_jwt_response import SignedJwtResponse
from .raw_client import AsyncRawManagementSignaturesClient, RawManagementSignaturesClient
from .types.sign_request_normalization import SignRequestNormalization


OMIT = typing.cast(typing.Any, ...)


class ManagementSignaturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManagementSignaturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManagementSignaturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManagementSignaturesClient
        """
        return self._raw_client

    def signature_management_controller_sign(
        self,
        *,
        plain_document: typing.Dict[str, typing.Any],
        key_id: typing.Optional[str] = OMIT,
        normalization: typing.Optional[SignRequestNormalization] = OMIT,
        proof_purpose: typing.Optional[str] = OMIT,
        options: typing.Optional[PartialTypeClass] = OMIT,
        embedded_verification_method: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProofDocument:
        """
        Sign a JSON document with default or defined key

        Parameters
        ----------
        plain_document : typing.Dict[str, typing.Any]

        key_id : typing.Optional[str]

        normalization : typing.Optional[SignRequestNormalization]

        proof_purpose : typing.Optional[str]

        options : typing.Optional[PartialTypeClass]

        embedded_verification_method : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProofDocument


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_signatures.signature_management_controller_sign(
            plain_document={"id": "document1", "content": "This is a sample document"},
        )
        """
        _response = self._raw_client.signature_management_controller_sign(
            plain_document=plain_document,
            key_id=key_id,
            normalization=normalization,
            proof_purpose=proof_purpose,
            options=options,
            embedded_verification_method=embedded_verification_method,
            request_options=request_options,
        )
        return _response.data

    def signature_management_controller_sign_jwt(
        self,
        *,
        body: typing.Dict[str, typing.Any],
        audience: typing.Optional[str] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        expiration_time: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        typ: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignedJwtResponse:
        """
        Sign a JSON document as JWT with default or defined key

        Parameters
        ----------
        body : typing.Dict[str, typing.Any]

        audience : typing.Optional[str]

        key_id : typing.Optional[str]

        expiration_time : typing.Optional[str]

        subject : typing.Optional[str]

        typ : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignedJwtResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_signatures.signature_management_controller_sign_jwt(
            body={"id": "document1", "content": "This is a sample document"},
        )
        """
        _response = self._raw_client.signature_management_controller_sign_jwt(
            body=body,
            audience=audience,
            key_id=key_id,
            expiration_time=expiration_time,
            subject=subject,
            typ=typ,
            request_options=request_options,
        )
        return _response.data

    def signature_management_controller_validate(
        self,
        *,
        proof_document: typing.Optional[ProofDocument] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProofDocument:
        """
        Validates a document that includes a `proof` property

        Parameters
        ----------
        proof_document : typing.Optional[ProofDocument]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProofDocument


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_signatures.signature_management_controller_validate()
        """
        _response = self._raw_client.signature_management_controller_validate(
            proof_document=proof_document, request_options=request_options
        )
        return _response.data

    def signature_management_controller_validate_jwt(
        self, *, jwt: str, jti: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Validates a signed JWT and returns the payload upon success

        Parameters
        ----------
        jwt : str
            The JWT to be validated

        jti : typing.Optional[bool]
            Whether to check the 'jti' claim in the JWT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_signatures.signature_management_controller_validate_jwt(
            jwt="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
        )
        """
        _response = self._raw_client.signature_management_controller_validate_jwt(
            jwt=jwt, jti=jti, request_options=request_options
        )
        return _response.data


class AsyncManagementSignaturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManagementSignaturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManagementSignaturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManagementSignaturesClient
        """
        return self._raw_client

    async def signature_management_controller_sign(
        self,
        *,
        plain_document: typing.Dict[str, typing.Any],
        key_id: typing.Optional[str] = OMIT,
        normalization: typing.Optional[SignRequestNormalization] = OMIT,
        proof_purpose: typing.Optional[str] = OMIT,
        options: typing.Optional[PartialTypeClass] = OMIT,
        embedded_verification_method: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProofDocument:
        """
        Sign a JSON document with default or defined key

        Parameters
        ----------
        plain_document : typing.Dict[str, typing.Any]

        key_id : typing.Optional[str]

        normalization : typing.Optional[SignRequestNormalization]

        proof_purpose : typing.Optional[str]

        options : typing.Optional[PartialTypeClass]

        embedded_verification_method : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProofDocument


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_signatures.signature_management_controller_sign(
                plain_document={
                    "id": "document1",
                    "content": "This is a sample document",
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.signature_management_controller_sign(
            plain_document=plain_document,
            key_id=key_id,
            normalization=normalization,
            proof_purpose=proof_purpose,
            options=options,
            embedded_verification_method=embedded_verification_method,
            request_options=request_options,
        )
        return _response.data

    async def signature_management_controller_sign_jwt(
        self,
        *,
        body: typing.Dict[str, typing.Any],
        audience: typing.Optional[str] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        expiration_time: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        typ: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignedJwtResponse:
        """
        Sign a JSON document as JWT with default or defined key

        Parameters
        ----------
        body : typing.Dict[str, typing.Any]

        audience : typing.Optional[str]

        key_id : typing.Optional[str]

        expiration_time : typing.Optional[str]

        subject : typing.Optional[str]

        typ : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignedJwtResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_signatures.signature_management_controller_sign_jwt(
                body={"id": "document1", "content": "This is a sample document"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.signature_management_controller_sign_jwt(
            body=body,
            audience=audience,
            key_id=key_id,
            expiration_time=expiration_time,
            subject=subject,
            typ=typ,
            request_options=request_options,
        )
        return _response.data

    async def signature_management_controller_validate(
        self,
        *,
        proof_document: typing.Optional[ProofDocument] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProofDocument:
        """
        Validates a document that includes a `proof` property

        Parameters
        ----------
        proof_document : typing.Optional[ProofDocument]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProofDocument


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_signatures.signature_management_controller_validate()


        asyncio.run(main())
        """
        _response = await self._raw_client.signature_management_controller_validate(
            proof_document=proof_document, request_options=request_options
        )
        return _response.data

    async def signature_management_controller_validate_jwt(
        self, *, jwt: str, jti: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Validates a signed JWT and returns the payload upon success

        Parameters
        ----------
        jwt : str
            The JWT to be validated

        jti : typing.Optional[bool]
            Whether to check the 'jti' claim in the JWT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_signatures.signature_management_controller_validate_jwt(
                jwt="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.signature_management_controller_validate_jwt(
            jwt=jwt, jti=jti, request_options=request_options
        )
        return _response.data
