

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.alter import Alter
from ..types.alter_birthday import AlterBirthday
from ..types.delete_alter_image_response import DeleteAlterImageResponse
from ..types.paginated_affiliation_response import PaginatedAffiliationResponse
from ..types.paginated_alter_response import PaginatedAlterResponse
from ..types.reorder_alter_images_response import ReorderAlterImagesResponse
from ..types.subsystem import Subsystem
from .raw_client import AsyncRawAltersClient, RawAltersClient
from .types.upload_alter_image_request_body import UploadAlterImageRequestBody
from .types.upload_alter_image_response import UploadAlterImageResponse


OMIT = typing.cast(typing.Any, ...)


class AltersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAltersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAltersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAltersClient
        """
        return self._raw_client

    def list_alters(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        subsystem_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAlterResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        subsystem_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedAlterResponse
            Paginated alters

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.list_alters()
        """
        _response = self._raw_client.list_alters(
            page=page, per_page=per_page, search=search, subsystem_id=subsystem_id, request_options=request_options
        )
        return _response.data

    def create_alter(
        self,
        *,
        name: str,
        surname: typing.Optional[str] = OMIT,
        pronouns: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        age: typing.Optional[str] = OMIT,
        gender: typing.Optional[str] = OMIT,
        birthday: typing.Optional[str] = OMIT,
        sexuality: typing.Optional[str] = OMIT,
        species: typing.Optional[str] = OMIT,
        alter_type: typing.Optional[str] = OMIT,
        job: typing.Optional[str] = OMIT,
        weapon: typing.Optional[str] = OMIT,
        system_roles: typing.Optional[typing.Sequence[str]] = OMIT,
        is_system_host: typing.Optional[bool] = OMIT,
        is_dormant: typing.Optional[bool] = OMIT,
        is_merged: typing.Optional[bool] = OMIT,
        soul_songs: typing.Optional[typing.Sequence[str]] = OMIT,
        interests: typing.Optional[typing.Sequence[str]] = OMIT,
        triggers: typing.Optional[typing.Sequence[str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Alter:
        """
        Parameters
        ----------
        name : str

        surname : typing.Optional[str]

        pronouns : typing.Optional[str]

        description : typing.Optional[str]

        age : typing.Optional[str]

        gender : typing.Optional[str]

        birthday : typing.Optional[str]

        sexuality : typing.Optional[str]

        species : typing.Optional[str]

        alter_type : typing.Optional[str]

        job : typing.Optional[str]

        weapon : typing.Optional[str]

        system_roles : typing.Optional[typing.Sequence[str]]

        is_system_host : typing.Optional[bool]

        is_dormant : typing.Optional[bool]

        is_merged : typing.Optional[bool]

        soul_songs : typing.Optional[typing.Sequence[str]]

        interests : typing.Optional[typing.Sequence[str]]

        triggers : typing.Optional[typing.Sequence[str]]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alter
            Created alter

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.create_alter(
            name="name",
        )
        """
        _response = self._raw_client.create_alter(
            name=name,
            surname=surname,
            pronouns=pronouns,
            description=description,
            age=age,
            gender=gender,
            birthday=birthday,
            sexuality=sexuality,
            species=species,
            alter_type=alter_type,
            job=job,
            weapon=weapon,
            system_roles=system_roles,
            is_system_host=is_system_host,
            is_dormant=is_dormant,
            is_merged=is_merged,
            soul_songs=soul_songs,
            interests=interests,
            triggers=triggers,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    def list_alter_birthdays(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AlterBirthday]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AlterBirthday]
            List of alter birthdays

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.list_alter_birthdays()
        """
        _response = self._raw_client.list_alter_birthdays(request_options=request_options)
        return _response.data

    def get_alter(self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Alter:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alter
            Alter

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.get_alter(
            alter_id="alterId",
        )
        """
        _response = self._raw_client.get_alter(alter_id, request_options=request_options)
        return _response.data

    def delete_alter(self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        alter_id : str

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
        client.alters.delete_alter(
            alter_id="alterId",
        )
        """
        _response = self._raw_client.delete_alter(alter_id, request_options=request_options)
        return _response.data

    def update_alter(
        self,
        alter_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        surname: typing.Optional[str] = OMIT,
        pronouns: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        age: typing.Optional[str] = OMIT,
        gender: typing.Optional[str] = OMIT,
        birthday: typing.Optional[str] = OMIT,
        sexuality: typing.Optional[str] = OMIT,
        species: typing.Optional[str] = OMIT,
        alter_type: typing.Optional[str] = OMIT,
        job: typing.Optional[str] = OMIT,
        weapon: typing.Optional[str] = OMIT,
        system_roles: typing.Optional[typing.Sequence[str]] = OMIT,
        is_system_host: typing.Optional[bool] = OMIT,
        is_dormant: typing.Optional[bool] = OMIT,
        is_merged: typing.Optional[bool] = OMIT,
        soul_songs: typing.Optional[typing.Sequence[str]] = OMIT,
        interests: typing.Optional[typing.Sequence[str]] = OMIT,
        triggers: typing.Optional[typing.Sequence[str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Alter:
        """
        Parameters
        ----------
        alter_id : str

        name : typing.Optional[str]

        surname : typing.Optional[str]

        pronouns : typing.Optional[str]

        description : typing.Optional[str]

        age : typing.Optional[str]

        gender : typing.Optional[str]

        birthday : typing.Optional[str]

        sexuality : typing.Optional[str]

        species : typing.Optional[str]

        alter_type : typing.Optional[str]

        job : typing.Optional[str]

        weapon : typing.Optional[str]

        system_roles : typing.Optional[typing.Sequence[str]]

        is_system_host : typing.Optional[bool]

        is_dormant : typing.Optional[bool]

        is_merged : typing.Optional[bool]

        soul_songs : typing.Optional[typing.Sequence[str]]

        interests : typing.Optional[typing.Sequence[str]]

        triggers : typing.Optional[typing.Sequence[str]]

        notes : typing.Optional[str]

        images : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alter
            Updated alter

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.update_alter(
            alter_id="alterId",
        )
        """
        _response = self._raw_client.update_alter(
            alter_id,
            name=name,
            surname=surname,
            pronouns=pronouns,
            description=description,
            age=age,
            gender=gender,
            birthday=birthday,
            sexuality=sexuality,
            species=species,
            alter_type=alter_type,
            job=job,
            weapon=weapon,
            system_roles=system_roles,
            is_system_host=is_system_host,
            is_dormant=is_dormant,
            is_merged=is_merged,
            soul_songs=soul_songs,
            interests=interests,
            triggers=triggers,
            notes=notes,
            images=images,
            request_options=request_options,
        )
        return _response.data

    def upload_alter_image(
        self,
        alter_id: str,
        *,
        request: UploadAlterImageRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadAlterImageResponse:
        """
        Parameters
        ----------
        alter_id : str

        request : UploadAlterImageRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadAlterImageResponse
            Image(s) uploaded

        Examples
        --------
        from fern.alters import UploadAlterImageRequestBodyContent

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.upload_alter_image(
            alter_id="alterId",
            request=UploadAlterImageRequestBodyContent(
                filename="filename",
                content="content",
            ),
        )
        """
        _response = self._raw_client.upload_alter_image(alter_id, request=request, request_options=request_options)
        return _response.data

    def delete_alter_image(self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        alter_id : str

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
        client.alters.delete_alter_image(
            alter_id="alterId",
        )
        """
        _response = self._raw_client.delete_alter_image(alter_id, request_options=request_options)
        return _response.data

    def delete_alter_image_by_id(
        self, alter_id: str, image_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteAlterImageResponse:
        """
        Parameters
        ----------
        alter_id : str

        image_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAlterImageResponse
            Image removed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.delete_alter_image_by_id(
            alter_id="alterId",
            image_id="imageId",
        )
        """
        _response = self._raw_client.delete_alter_image_by_id(alter_id, image_id, request_options=request_options)
        return _response.data

    def reorder_alter_images(
        self, alter_id: str, *, image_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> ReorderAlterImagesResponse:
        """
        Parameters
        ----------
        alter_id : str

        image_ids : typing.Sequence[str]
            Array of image IDs in desired order (first becomes primary)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReorderAlterImagesResponse
            Images reordered

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.reorder_alter_images(
            alter_id="alterId",
            image_ids=["imageIds"],
        )
        """
        _response = self._raw_client.reorder_alter_images(
            alter_id, image_ids=image_ids, request_options=request_options
        )
        return _response.data

    def get_alter_affiliations(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PaginatedAffiliationResponse:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedAffiliationResponse
            Affiliations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.get_alter_affiliations(
            alter_id="alterId",
        )
        """
        _response = self._raw_client.get_alter_affiliations(alter_id, request_options=request_options)
        return _response.data

    def set_alter_affiliations(
        self,
        alter_id: str,
        *,
        affiliation_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAffiliationResponse:
        """
        Parameters
        ----------
        alter_id : str

        affiliation_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedAffiliationResponse
            Updated affiliations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.set_alter_affiliations(
            alter_id="alterId",
            affiliation_ids=["affiliationIds"],
        )
        """
        _response = self._raw_client.set_alter_affiliations(
            alter_id, affiliation_ids=affiliation_ids, request_options=request_options
        )
        return _response.data

    def remove_alter_affiliation(
        self, alter_id: str, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        alter_id : str

        affiliation_id : str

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
        client.alters.remove_alter_affiliation(
            alter_id="alterId",
            affiliation_id="affiliationId",
        )
        """
        _response = self._raw_client.remove_alter_affiliation(alter_id, affiliation_id, request_options=request_options)
        return _response.data

    def set_alter_subsystem(
        self, alter_id_: str, *, alter_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[Subsystem]:
        """
        Assigns a subsystem to the alter. Omit body or send empty to remove.

        Parameters
        ----------
        alter_id_ : str

        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Subsystem]
            Updated subsystem

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alters.set_alter_subsystem(
            alter_id_="alterId",
            alter_id="alterId",
        )
        """
        _response = self._raw_client.set_alter_subsystem(alter_id_, alter_id=alter_id, request_options=request_options)
        return _response.data


class AsyncAltersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAltersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAltersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAltersClient
        """
        return self._raw_client

    async def list_alters(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        subsystem_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAlterResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        subsystem_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedAlterResponse
            Paginated alters

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.list_alters()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_alters(
            page=page, per_page=per_page, search=search, subsystem_id=subsystem_id, request_options=request_options
        )
        return _response.data

    async def create_alter(
        self,
        *,
        name: str,
        surname: typing.Optional[str] = OMIT,
        pronouns: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        age: typing.Optional[str] = OMIT,
        gender: typing.Optional[str] = OMIT,
        birthday: typing.Optional[str] = OMIT,
        sexuality: typing.Optional[str] = OMIT,
        species: typing.Optional[str] = OMIT,
        alter_type: typing.Optional[str] = OMIT,
        job: typing.Optional[str] = OMIT,
        weapon: typing.Optional[str] = OMIT,
        system_roles: typing.Optional[typing.Sequence[str]] = OMIT,
        is_system_host: typing.Optional[bool] = OMIT,
        is_dormant: typing.Optional[bool] = OMIT,
        is_merged: typing.Optional[bool] = OMIT,
        soul_songs: typing.Optional[typing.Sequence[str]] = OMIT,
        interests: typing.Optional[typing.Sequence[str]] = OMIT,
        triggers: typing.Optional[typing.Sequence[str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Alter:
        """
        Parameters
        ----------
        name : str

        surname : typing.Optional[str]

        pronouns : typing.Optional[str]

        description : typing.Optional[str]

        age : typing.Optional[str]

        gender : typing.Optional[str]

        birthday : typing.Optional[str]

        sexuality : typing.Optional[str]

        species : typing.Optional[str]

        alter_type : typing.Optional[str]

        job : typing.Optional[str]

        weapon : typing.Optional[str]

        system_roles : typing.Optional[typing.Sequence[str]]

        is_system_host : typing.Optional[bool]

        is_dormant : typing.Optional[bool]

        is_merged : typing.Optional[bool]

        soul_songs : typing.Optional[typing.Sequence[str]]

        interests : typing.Optional[typing.Sequence[str]]

        triggers : typing.Optional[typing.Sequence[str]]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alter
            Created alter

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.create_alter(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_alter(
            name=name,
            surname=surname,
            pronouns=pronouns,
            description=description,
            age=age,
            gender=gender,
            birthday=birthday,
            sexuality=sexuality,
            species=species,
            alter_type=alter_type,
            job=job,
            weapon=weapon,
            system_roles=system_roles,
            is_system_host=is_system_host,
            is_dormant=is_dormant,
            is_merged=is_merged,
            soul_songs=soul_songs,
            interests=interests,
            triggers=triggers,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    async def list_alter_birthdays(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AlterBirthday]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AlterBirthday]
            List of alter birthdays

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.list_alter_birthdays()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_alter_birthdays(request_options=request_options)
        return _response.data

    async def get_alter(self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Alter:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alter
            Alter

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.get_alter(
                alter_id="alterId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alter(alter_id, request_options=request_options)
        return _response.data

    async def delete_alter(self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        alter_id : str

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
            await client.alters.delete_alter(
                alter_id="alterId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_alter(alter_id, request_options=request_options)
        return _response.data

    async def update_alter(
        self,
        alter_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        surname: typing.Optional[str] = OMIT,
        pronouns: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        age: typing.Optional[str] = OMIT,
        gender: typing.Optional[str] = OMIT,
        birthday: typing.Optional[str] = OMIT,
        sexuality: typing.Optional[str] = OMIT,
        species: typing.Optional[str] = OMIT,
        alter_type: typing.Optional[str] = OMIT,
        job: typing.Optional[str] = OMIT,
        weapon: typing.Optional[str] = OMIT,
        system_roles: typing.Optional[typing.Sequence[str]] = OMIT,
        is_system_host: typing.Optional[bool] = OMIT,
        is_dormant: typing.Optional[bool] = OMIT,
        is_merged: typing.Optional[bool] = OMIT,
        soul_songs: typing.Optional[typing.Sequence[str]] = OMIT,
        interests: typing.Optional[typing.Sequence[str]] = OMIT,
        triggers: typing.Optional[typing.Sequence[str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Alter:
        """
        Parameters
        ----------
        alter_id : str

        name : typing.Optional[str]

        surname : typing.Optional[str]

        pronouns : typing.Optional[str]

        description : typing.Optional[str]

        age : typing.Optional[str]

        gender : typing.Optional[str]

        birthday : typing.Optional[str]

        sexuality : typing.Optional[str]

        species : typing.Optional[str]

        alter_type : typing.Optional[str]

        job : typing.Optional[str]

        weapon : typing.Optional[str]

        system_roles : typing.Optional[typing.Sequence[str]]

        is_system_host : typing.Optional[bool]

        is_dormant : typing.Optional[bool]

        is_merged : typing.Optional[bool]

        soul_songs : typing.Optional[typing.Sequence[str]]

        interests : typing.Optional[typing.Sequence[str]]

        triggers : typing.Optional[typing.Sequence[str]]

        notes : typing.Optional[str]

        images : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alter
            Updated alter

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.update_alter(
                alter_id="alterId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_alter(
            alter_id,
            name=name,
            surname=surname,
            pronouns=pronouns,
            description=description,
            age=age,
            gender=gender,
            birthday=birthday,
            sexuality=sexuality,
            species=species,
            alter_type=alter_type,
            job=job,
            weapon=weapon,
            system_roles=system_roles,
            is_system_host=is_system_host,
            is_dormant=is_dormant,
            is_merged=is_merged,
            soul_songs=soul_songs,
            interests=interests,
            triggers=triggers,
            notes=notes,
            images=images,
            request_options=request_options,
        )
        return _response.data

    async def upload_alter_image(
        self,
        alter_id: str,
        *,
        request: UploadAlterImageRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadAlterImageResponse:
        """
        Parameters
        ----------
        alter_id : str

        request : UploadAlterImageRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadAlterImageResponse
            Image(s) uploaded

        Examples
        --------
        import asyncio

        from fern.alters import UploadAlterImageRequestBodyContent

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.upload_alter_image(
                alter_id="alterId",
                request=UploadAlterImageRequestBodyContent(
                    filename="filename",
                    content="content",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_alter_image(
            alter_id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_alter_image(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        alter_id : str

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
            await client.alters.delete_alter_image(
                alter_id="alterId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_alter_image(alter_id, request_options=request_options)
        return _response.data

    async def delete_alter_image_by_id(
        self, alter_id: str, image_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteAlterImageResponse:
        """
        Parameters
        ----------
        alter_id : str

        image_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAlterImageResponse
            Image removed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.delete_alter_image_by_id(
                alter_id="alterId",
                image_id="imageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_alter_image_by_id(alter_id, image_id, request_options=request_options)
        return _response.data

    async def reorder_alter_images(
        self, alter_id: str, *, image_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> ReorderAlterImagesResponse:
        """
        Parameters
        ----------
        alter_id : str

        image_ids : typing.Sequence[str]
            Array of image IDs in desired order (first becomes primary)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReorderAlterImagesResponse
            Images reordered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.reorder_alter_images(
                alter_id="alterId",
                image_ids=["imageIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reorder_alter_images(
            alter_id, image_ids=image_ids, request_options=request_options
        )
        return _response.data

    async def get_alter_affiliations(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PaginatedAffiliationResponse:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedAffiliationResponse
            Affiliations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.get_alter_affiliations(
                alter_id="alterId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alter_affiliations(alter_id, request_options=request_options)
        return _response.data

    async def set_alter_affiliations(
        self,
        alter_id: str,
        *,
        affiliation_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAffiliationResponse:
        """
        Parameters
        ----------
        alter_id : str

        affiliation_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedAffiliationResponse
            Updated affiliations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.set_alter_affiliations(
                alter_id="alterId",
                affiliation_ids=["affiliationIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_alter_affiliations(
            alter_id, affiliation_ids=affiliation_ids, request_options=request_options
        )
        return _response.data

    async def remove_alter_affiliation(
        self, alter_id: str, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        alter_id : str

        affiliation_id : str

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
            await client.alters.remove_alter_affiliation(
                alter_id="alterId",
                affiliation_id="affiliationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_alter_affiliation(
            alter_id, affiliation_id, request_options=request_options
        )
        return _response.data

    async def set_alter_subsystem(
        self, alter_id_: str, *, alter_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[Subsystem]:
        """
        Assigns a subsystem to the alter. Omit body or send empty to remove.

        Parameters
        ----------
        alter_id_ : str

        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Subsystem]
            Updated subsystem

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alters.set_alter_subsystem(
                alter_id_="alterId",
                alter_id="alterId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_alter_subsystem(
            alter_id_, alter_id=alter_id, request_options=request_options
        )
        return _response.data
