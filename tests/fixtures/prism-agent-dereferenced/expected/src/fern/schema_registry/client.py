

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.credential_schema_response import CredentialSchemaResponse
from ..types.credential_schema_response_page import CredentialSchemaResponsePage
from .raw_client import AsyncRawSchemaRegistryClient, RawSchemaRegistryClient


OMIT = typing.cast(typing.Any, ...)


class SchemaRegistryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSchemaRegistryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSchemaRegistryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSchemaRegistryClient
        """
        return self._raw_client

    def lookup_schemas_by_query(
        self,
        *,
        author: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        order: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialSchemaResponsePage:
        """
        Lookup schemas by `author`, `name`, `tags` parameters and control the pagination by `offset` and `limit` parameters

        Parameters
        ----------
        author : typing.Optional[str]

        name : typing.Optional[str]

        version : typing.Optional[str]

        tags : typing.Optional[str]

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        order : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialSchemaResponsePage
            Collection of CredentialSchema records.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.schema_registry.lookup_schemas_by_query(
            author="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
            name="DrivingLicense",
            version="1.0.0",
            tags="driving",
        )
        """
        _response = self._raw_client.lookup_schemas_by_query(
            author=author,
            name=name,
            version=version,
            tags=tags,
            offset=offset,
            limit=limit,
            order=order,
            request_options=request_options,
        )
        return _response.data

    def create_schema(
        self,
        *,
        name: str,
        version: str,
        type: str,
        schema: typing.Any,
        author: str,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialSchemaResponse:
        """
        Create the new credential schema record with metadata and internal JSON Schema on behalf of Cloud Agent. The credential schema will be signed by the keys of Cloud Agent and issued by the DID that corresponds to it.

        Parameters
        ----------
        name : str
            A human-readable name for the credential schema. A piece of Metadata.

        version : str
            Denotes the revision of a given Credential Schema. It should follow semantic version convention to describe the impact of the schema evolution.

        type : str
            This field resolves to a JSON schema with details about the schema metadata that applies to the schema. A piece of Metadata.

        schema : typing.Any

        author : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        description : typing.Optional[str]
            A human-readable description of the credential schema

        tags : typing.Optional[typing.Sequence[str]]
            Tokens that allow to lookup and filter the credential schema records.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialSchemaResponse
            The new credential schema record is successfully created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.schema_registry.create_schema(
            name="DrivingLicense",
            version="1.0.0",
            description="Simple credential schema for the driving licence verifiable credential.",
            type="https://w3c-ccg.github.io/vc-json-schemas/schema/2.0/schema.json",
            schema={
                "$id": "https://example.com/driving-license-1.0",
                "$schema": "https://json-schema.org/draft/2020-12/schema",
                "description": "Driving License",
                "type": "object",
                "properties": {
                    "emailAddress": {"type": "string", "format": "email"},
                    "givenName": {"type": "string"},
                    "familyName": {"type": "string"},
                    "dateOfIssuance": {"type": "string", "format": "date-time"},
                    "drivingLicenseID": {"type": "string"},
                    "drivingClass": {"type": "integer"},
                },
                "required": [
                    "emailAddress",
                    "familyName",
                    "dateOfIssuance",
                    "drivingLicenseID",
                    "drivingClass",
                ],
                "additionalProperties": False,
            },
            tags=["driving", "licence", "id"],
            author="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
        )
        """
        _response = self._raw_client.create_schema(
            name=name,
            version=version,
            type=type,
            schema=schema,
            author=author,
            description=description,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def update_schema(
        self,
        author_: str,
        id: str,
        *,
        name: str,
        version: str,
        type: str,
        schema: typing.Any,
        author: str,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialSchemaResponse:
        """
        Publish the new version of the credential schema record with metadata and internal JSON Schema on behalf of Cloud Agent. The credential schema will be signed by the keys of Cloud Agent and issued by the DID that corresponds to it.

        Parameters
        ----------
        author_ : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        id : str
            A locally unique identifier to address the schema. UUID is generated by the backend.

        name : str
            A human-readable name for the credential schema. A piece of Metadata.

        version : str
            Denotes the revision of a given Credential Schema. It should follow semantic version convention to describe the impact of the schema evolution.

        type : str
            This field resolves to a JSON schema with details about the schema metadata that applies to the schema. A piece of Metadata.

        schema : typing.Any

        author : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        description : typing.Optional[str]
            A human-readable description of the credential schema

        tags : typing.Optional[typing.Sequence[str]]
            Tokens that allow to lookup and filter the credential schema records.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialSchemaResponse
            The credential schema record is successfully updated

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.schema_registry.update_schema(
            author_="author",
            id="id",
            name="DrivingLicense",
            version="1.0.0",
            description="Simple credential schema for the driving licence verifiable credential.",
            type="https://w3c-ccg.github.io/vc-json-schemas/schema/2.0/schema.json",
            schema={
                "$id": "https://example.com/driving-license-1.0",
                "$schema": "https://json-schema.org/draft/2020-12/schema",
                "description": "Driving License",
                "type": "object",
                "properties": {
                    "emailAddress": {"type": "string", "format": "email"},
                    "givenName": {"type": "string"},
                    "familyName": {"type": "string"},
                    "dateOfIssuance": {"type": "string", "format": "date-time"},
                    "drivingLicenseID": {"type": "string"},
                    "drivingClass": {"type": "integer"},
                },
                "required": [
                    "emailAddress",
                    "familyName",
                    "dateOfIssuance",
                    "drivingLicenseID",
                    "drivingClass",
                ],
                "additionalProperties": False,
            },
            tags=["driving", "licence", "id"],
            author="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
        )
        """
        _response = self._raw_client.update_schema(
            author_,
            id,
            name=name,
            version=version,
            type=type,
            schema=schema,
            author=author,
            description=description,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def get_schema_by_id(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialSchemaResponse:
        """
        Fetch the credential schema by the unique identifier

        Parameters
        ----------
        guid : str
            Globally unique identifier of the credential schema record

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialSchemaResponse
            CredentialSchema found by `guid`

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.schema_registry.get_schema_by_id(
            guid="guid",
        )
        """
        _response = self._raw_client.get_schema_by_id(guid, request_options=request_options)
        return _response.data

    def test(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Trace the request input from the point of view of the server

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.schema_registry.test()
        """
        _response = self._raw_client.test(request_options=request_options)
        return _response.data


class AsyncSchemaRegistryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSchemaRegistryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSchemaRegistryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSchemaRegistryClient
        """
        return self._raw_client

    async def lookup_schemas_by_query(
        self,
        *,
        author: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        order: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialSchemaResponsePage:
        """
        Lookup schemas by `author`, `name`, `tags` parameters and control the pagination by `offset` and `limit` parameters

        Parameters
        ----------
        author : typing.Optional[str]

        name : typing.Optional[str]

        version : typing.Optional[str]

        tags : typing.Optional[str]

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        order : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialSchemaResponsePage
            Collection of CredentialSchema records.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.schema_registry.lookup_schemas_by_query(
                author="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
                name="DrivingLicense",
                version="1.0.0",
                tags="driving",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.lookup_schemas_by_query(
            author=author,
            name=name,
            version=version,
            tags=tags,
            offset=offset,
            limit=limit,
            order=order,
            request_options=request_options,
        )
        return _response.data

    async def create_schema(
        self,
        *,
        name: str,
        version: str,
        type: str,
        schema: typing.Any,
        author: str,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialSchemaResponse:
        """
        Create the new credential schema record with metadata and internal JSON Schema on behalf of Cloud Agent. The credential schema will be signed by the keys of Cloud Agent and issued by the DID that corresponds to it.

        Parameters
        ----------
        name : str
            A human-readable name for the credential schema. A piece of Metadata.

        version : str
            Denotes the revision of a given Credential Schema. It should follow semantic version convention to describe the impact of the schema evolution.

        type : str
            This field resolves to a JSON schema with details about the schema metadata that applies to the schema. A piece of Metadata.

        schema : typing.Any

        author : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        description : typing.Optional[str]
            A human-readable description of the credential schema

        tags : typing.Optional[typing.Sequence[str]]
            Tokens that allow to lookup and filter the credential schema records.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialSchemaResponse
            The new credential schema record is successfully created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.schema_registry.create_schema(
                name="DrivingLicense",
                version="1.0.0",
                description="Simple credential schema for the driving licence verifiable credential.",
                type="https://w3c-ccg.github.io/vc-json-schemas/schema/2.0/schema.json",
                schema={
                    "$id": "https://example.com/driving-license-1.0",
                    "$schema": "https://json-schema.org/draft/2020-12/schema",
                    "description": "Driving License",
                    "type": "object",
                    "properties": {
                        "emailAddress": {"type": "string", "format": "email"},
                        "givenName": {"type": "string"},
                        "familyName": {"type": "string"},
                        "dateOfIssuance": {"type": "string", "format": "date-time"},
                        "drivingLicenseID": {"type": "string"},
                        "drivingClass": {"type": "integer"},
                    },
                    "required": [
                        "emailAddress",
                        "familyName",
                        "dateOfIssuance",
                        "drivingLicenseID",
                        "drivingClass",
                    ],
                    "additionalProperties": False,
                },
                tags=["driving", "licence", "id"],
                author="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_schema(
            name=name,
            version=version,
            type=type,
            schema=schema,
            author=author,
            description=description,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def update_schema(
        self,
        author_: str,
        id: str,
        *,
        name: str,
        version: str,
        type: str,
        schema: typing.Any,
        author: str,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialSchemaResponse:
        """
        Publish the new version of the credential schema record with metadata and internal JSON Schema on behalf of Cloud Agent. The credential schema will be signed by the keys of Cloud Agent and issued by the DID that corresponds to it.

        Parameters
        ----------
        author_ : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        id : str
            A locally unique identifier to address the schema. UUID is generated by the backend.

        name : str
            A human-readable name for the credential schema. A piece of Metadata.

        version : str
            Denotes the revision of a given Credential Schema. It should follow semantic version convention to describe the impact of the schema evolution.

        type : str
            This field resolves to a JSON schema with details about the schema metadata that applies to the schema. A piece of Metadata.

        schema : typing.Any

        author : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        description : typing.Optional[str]
            A human-readable description of the credential schema

        tags : typing.Optional[typing.Sequence[str]]
            Tokens that allow to lookup and filter the credential schema records.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialSchemaResponse
            The credential schema record is successfully updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.schema_registry.update_schema(
                author_="author",
                id="id",
                name="DrivingLicense",
                version="1.0.0",
                description="Simple credential schema for the driving licence verifiable credential.",
                type="https://w3c-ccg.github.io/vc-json-schemas/schema/2.0/schema.json",
                schema={
                    "$id": "https://example.com/driving-license-1.0",
                    "$schema": "https://json-schema.org/draft/2020-12/schema",
                    "description": "Driving License",
                    "type": "object",
                    "properties": {
                        "emailAddress": {"type": "string", "format": "email"},
                        "givenName": {"type": "string"},
                        "familyName": {"type": "string"},
                        "dateOfIssuance": {"type": "string", "format": "date-time"},
                        "drivingLicenseID": {"type": "string"},
                        "drivingClass": {"type": "integer"},
                    },
                    "required": [
                        "emailAddress",
                        "familyName",
                        "dateOfIssuance",
                        "drivingLicenseID",
                        "drivingClass",
                    ],
                    "additionalProperties": False,
                },
                tags=["driving", "licence", "id"],
                author="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_schema(
            author_,
            id,
            name=name,
            version=version,
            type=type,
            schema=schema,
            author=author,
            description=description,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def get_schema_by_id(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialSchemaResponse:
        """
        Fetch the credential schema by the unique identifier

        Parameters
        ----------
        guid : str
            Globally unique identifier of the credential schema record

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialSchemaResponse
            CredentialSchema found by `guid`

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.schema_registry.get_schema_by_id(
                guid="guid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_schema_by_id(guid, request_options=request_options)
        return _response.data

    async def test(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Trace the request input from the point of view of the server

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.schema_registry.test()


        asyncio.run(main())
        """
        _response = await self._raw_client.test(request_options=request_options)
        return _response.data
