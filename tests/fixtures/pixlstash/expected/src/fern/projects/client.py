

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.project_attachment_response import ProjectAttachmentResponse
from ..types.project_delete_response import ProjectDeleteResponse
from ..types.project_membership_response import ProjectMembershipResponse
from ..types.project_picture_set_response import ProjectPictureSetResponse
from ..types.project_response import ProjectResponse
from ..types.project_summary_response import ProjectSummaryResponse
from .raw_client import AsyncRawProjectsClient, RawProjectsClient


OMIT = typing.cast(typing.Any, ...)


class ProjectsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProjectsClient
        """
        return self._raw_client

    def list_projects(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[ProjectResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.list_projects()
        """
        _response = self._raw_client.list_projects(request_options=request_options)
        return _response.data

    def create_project(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        cover_image_path: typing.Optional[str] = OMIT,
        extra_metadata: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectResponse:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        cover_image_path : typing.Optional[str]

        extra_metadata : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.create_project(
            name="name",
        )
        """
        _response = self._raw_client.create_project(
            name=name,
            description=description,
            cover_image_path=cover_image_path,
            extra_metadata=extra_metadata,
            request_options=request_options,
        )
        return _response.data

    def get_batch_project_membership(
        self,
        *,
        picture_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectMembershipResponse:
        """
        Given a list of picture IDs, returns project_assignments (project_id → [picture_ids]) and unassigned_picture_ids ([picture_ids with no project membership]). Used by the AddToProject menu to load membership in a single request.

        Parameters
        ----------
        picture_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectMembershipResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.get_batch_project_membership()
        """
        _response = self._raw_client.get_batch_project_membership(
            picture_ids=picture_ids, request_options=request_options
        )
        return _response.data

    def list_project_picture_sets(
        self, id_or_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProjectPictureSetResponse]:
        """
        Returns all picture sets that belong to the given project. ``id_or_name`` may be a numeric ID or a project name (case-insensitive).

        Parameters
        ----------
        id_or_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectPictureSetResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.list_project_picture_sets(
            id_or_name="1",
        )
        """
        _response = self._raw_client.list_project_picture_sets(id_or_name, request_options=request_options)
        return _response.data

    def get_project(
        self, id_or_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectResponse:
        """
        Returns the project matching the given numeric ID or name (case-insensitive).

        Parameters
        ----------
        id_or_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.get_project(
            id_or_name="1",
        )
        """
        _response = self._raw_client.get_project(id_or_name, request_options=request_options)
        return _response.data

    def update_project(
        self,
        project_id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        cover_image_path: typing.Optional[str] = OMIT,
        extra_metadata: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectResponse:
        """
        Parameters
        ----------
        project_id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        cover_image_path : typing.Optional[str]

        extra_metadata : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.update_project(
            project_id=1,
        )
        """
        _response = self._raw_client.update_project(
            project_id,
            name=name,
            description=description,
            cover_image_path=cover_image_path,
            extra_metadata=extra_metadata,
            request_options=request_options,
        )
        return _response.data

    def delete_project(
        self, project_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectDeleteResponse:
        """
        Delete a project.

        Characters and picture sets belonging to the project have their
        project_id nulled (they become unassigned).  Attachments and their
        files are permanently removed.

        Parameters
        ----------
        project_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectDeleteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.delete_project(
            project_id=1,
        )
        """
        _response = self._raw_client.delete_project(project_id, request_options=request_options)
        return _response.data

    def get_project_summary(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectSummaryResponse:
        """
        Returns the number of pictures assigned to a project. Use 'UNASSIGNED' as project_id to count pictures with no project.

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectSummaryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.get_project_summary(
            project_id="1",
        )
        """
        _response = self._raw_client.get_project_summary(project_id, request_options=request_options)
        return _response.data

    def export_project(
        self,
        project_id: int,
        *,
        include_pictures: typing.Optional[bool] = None,
        include_attachments: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Download a ZIP archive of the project: metadata, attachment files, and optionally all pictures belonging to its characters and picture sets.

        Parameters
        ----------
        project_id : int

        include_pictures : typing.Optional[bool]

        include_attachments : typing.Optional[bool]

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
        client.projects.export_project(
            project_id=1,
        )
        """
        _response = self._raw_client.export_project(
            project_id,
            include_pictures=include_pictures,
            include_attachments=include_attachments,
            request_options=request_options,
        )
        return _response.data

    def list_attachments(
        self, project_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProjectAttachmentResponse]:
        """
        Parameters
        ----------
        project_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectAttachmentResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.list_attachments(
            project_id=1,
        )
        """
        _response = self._raw_client.list_attachments(project_id, request_options=request_options)
        return _response.data

    def upload_attachment(
        self, project_id: int, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectAttachmentResponse:
        """
        Parameters
        ----------
        project_id : int

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectAttachmentResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.upload_attachment(
            project_id=1,
        )
        """
        _response = self._raw_client.upload_attachment(project_id, file=file, request_options=request_options)
        return _response.data

    def add_url_attachment(
        self,
        project_id: int,
        *,
        url: str,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectAttachmentResponse:
        """
        Parameters
        ----------
        project_id : int

        url : str

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectAttachmentResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.add_url_attachment(
            project_id=1,
            url="url",
        )
        """
        _response = self._raw_client.add_url_attachment(
            project_id, url=url, title=title, request_options=request_options
        )
        return _response.data

    def download_attachment(
        self, project_id: int, attachment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        project_id : int

        attachment_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.download_attachment(
            project_id=1,
            attachment_id=1,
        )
        """
        with self._raw_client.download_attachment(project_id, attachment_id, request_options=request_options) as r:
            yield from r.data

    def delete_attachment(
        self, project_id: int, attachment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectDeleteResponse:
        """
        Parameters
        ----------
        project_id : int

        attachment_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectDeleteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.delete_attachment(
            project_id=1,
            attachment_id=1,
        )
        """
        _response = self._raw_client.delete_attachment(project_id, attachment_id, request_options=request_options)
        return _response.data


class AsyncProjectsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProjectsClient
        """
        return self._raw_client

    async def list_projects(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProjectResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.list_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_projects(request_options=request_options)
        return _response.data

    async def create_project(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        cover_image_path: typing.Optional[str] = OMIT,
        extra_metadata: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectResponse:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        cover_image_path : typing.Optional[str]

        extra_metadata : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.create_project(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_project(
            name=name,
            description=description,
            cover_image_path=cover_image_path,
            extra_metadata=extra_metadata,
            request_options=request_options,
        )
        return _response.data

    async def get_batch_project_membership(
        self,
        *,
        picture_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectMembershipResponse:
        """
        Given a list of picture IDs, returns project_assignments (project_id → [picture_ids]) and unassigned_picture_ids ([picture_ids with no project membership]). Used by the AddToProject menu to load membership in a single request.

        Parameters
        ----------
        picture_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectMembershipResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.get_batch_project_membership()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_batch_project_membership(
            picture_ids=picture_ids, request_options=request_options
        )
        return _response.data

    async def list_project_picture_sets(
        self, id_or_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProjectPictureSetResponse]:
        """
        Returns all picture sets that belong to the given project. ``id_or_name`` may be a numeric ID or a project name (case-insensitive).

        Parameters
        ----------
        id_or_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectPictureSetResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.list_project_picture_sets(
                id_or_name="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_project_picture_sets(id_or_name, request_options=request_options)
        return _response.data

    async def get_project(
        self, id_or_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectResponse:
        """
        Returns the project matching the given numeric ID or name (case-insensitive).

        Parameters
        ----------
        id_or_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.get_project(
                id_or_name="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project(id_or_name, request_options=request_options)
        return _response.data

    async def update_project(
        self,
        project_id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        cover_image_path: typing.Optional[str] = OMIT,
        extra_metadata: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectResponse:
        """
        Parameters
        ----------
        project_id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        cover_image_path : typing.Optional[str]

        extra_metadata : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.update_project(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project(
            project_id,
            name=name,
            description=description,
            cover_image_path=cover_image_path,
            extra_metadata=extra_metadata,
            request_options=request_options,
        )
        return _response.data

    async def delete_project(
        self, project_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectDeleteResponse:
        """
        Delete a project.

        Characters and picture sets belonging to the project have their
        project_id nulled (they become unassigned).  Attachments and their
        files are permanently removed.

        Parameters
        ----------
        project_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectDeleteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.delete_project(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project(project_id, request_options=request_options)
        return _response.data

    async def get_project_summary(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectSummaryResponse:
        """
        Returns the number of pictures assigned to a project. Use 'UNASSIGNED' as project_id to count pictures with no project.

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectSummaryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.get_project_summary(
                project_id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_summary(project_id, request_options=request_options)
        return _response.data

    async def export_project(
        self,
        project_id: int,
        *,
        include_pictures: typing.Optional[bool] = None,
        include_attachments: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Download a ZIP archive of the project: metadata, attachment files, and optionally all pictures belonging to its characters and picture sets.

        Parameters
        ----------
        project_id : int

        include_pictures : typing.Optional[bool]

        include_attachments : typing.Optional[bool]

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
            await client.projects.export_project(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_project(
            project_id,
            include_pictures=include_pictures,
            include_attachments=include_attachments,
            request_options=request_options,
        )
        return _response.data

    async def list_attachments(
        self, project_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProjectAttachmentResponse]:
        """
        Parameters
        ----------
        project_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProjectAttachmentResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.list_attachments(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_attachments(project_id, request_options=request_options)
        return _response.data

    async def upload_attachment(
        self, project_id: int, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectAttachmentResponse:
        """
        Parameters
        ----------
        project_id : int

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectAttachmentResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.upload_attachment(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_attachment(project_id, file=file, request_options=request_options)
        return _response.data

    async def add_url_attachment(
        self,
        project_id: int,
        *,
        url: str,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectAttachmentResponse:
        """
        Parameters
        ----------
        project_id : int

        url : str

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectAttachmentResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.add_url_attachment(
                project_id=1,
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_url_attachment(
            project_id, url=url, title=title, request_options=request_options
        )
        return _response.data

    async def download_attachment(
        self, project_id: int, attachment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        project_id : int

        attachment_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.download_attachment(
                project_id=1,
                attachment_id=1,
            )


        asyncio.run(main())
        """
        async with self._raw_client.download_attachment(
            project_id, attachment_id, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def delete_attachment(
        self, project_id: int, attachment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectDeleteResponse:
        """
        Parameters
        ----------
        project_id : int

        attachment_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectDeleteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.delete_attachment(
                project_id=1,
                attachment_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_attachment(project_id, attachment_id, request_options=request_options)
        return _response.data
