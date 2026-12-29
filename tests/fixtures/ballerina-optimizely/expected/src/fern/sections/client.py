

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.section import Section
from ..types.variation import Variation
from .raw_client import AsyncRawSectionsClient, RawSectionsClient


OMIT = typing.cast(typing.Any, ...)


class SectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSectionsClient
        """
        return self._raw_client

    def get_experiment_sections(
        self,
        experiment_id: int,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Section]:
        """
        (BETA) Get a list of all Sections in a Multivariate Test

        Parameters
        ----------
        experiment_id : int
            The Experiment ID of the Multivariate Test you want to get Sections for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Section]
            Return Sections

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sections.get_experiment_sections(
            experiment_id=1,
        )
        """
        _response = self._raw_client.get_experiment_sections(
            experiment_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_section(
        self,
        experiment_id_: int,
        *,
        variations: typing.Sequence[Variation],
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        experiment_id: typing.Optional[int] = OMIT,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Section:
        """
        (BETA) Add a new Section to the Multivariate Test specified by `experiment_id`

        Parameters
        ----------
        experiment_id_ : int
            The Experiment ID of the Multivariate Test you want to create a Section in

        variations : typing.Sequence[Variation]

        archived : typing.Optional[bool]
            Whether or not the Section has been archived

        description : typing.Optional[str]
            A short description of this Section

        experiment_id : typing.Optional[int]
            The ID of the Multivariate Test this Section belongs to

        id : typing.Optional[int]
            The ID of this Section

        name : typing.Optional[str]
            The name of this Section

        project_id : typing.Optional[int]
            The ID of the project that this Section belongs to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Section
            Section Created

        Examples
        --------
        from fern import FernApi, Variation

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sections.create_section(
            experiment_id_=1,
            variations=[
                Variation(
                    weight=1,
                )
            ],
        )
        """
        _response = self._raw_client.create_section(
            experiment_id_,
            variations=variations,
            archived=archived,
            description=description,
            experiment_id=experiment_id,
            id=id,
            name=name,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    def get_section(
        self, experiment_id: int, section_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Section:
        """
        (BETA) Get metadata for a single Multivariate Test Section

        Parameters
        ----------
        experiment_id : int
            The ID of the Multivariate Test the requested Section is part of

        section_id : int
            The ID of the Section you want to read

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Section
            Return Section info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sections.get_section(
            experiment_id=1,
            section_id=1,
        )
        """
        _response = self._raw_client.get_section(experiment_id, section_id, request_options=request_options)
        return _response.data

    def delete_section(
        self, experiment_id: int, section_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        (BETA) Archive a Section by ID within the specified Multivariate Test

        Parameters
        ----------
        experiment_id : int
            The ID of the Multivariate Test the requested Section is part of

        section_id : int
            The ID of the Section you want to archive within the given Experiment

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
        client.sections.delete_section(
            experiment_id=1,
            section_id=1,
        )
        """
        _response = self._raw_client.delete_section(experiment_id, section_id, request_options=request_options)
        return _response.data

    def update_section(
        self,
        experiment_id: int,
        section_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        variations: typing.Optional[typing.Sequence[Variation]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Section:
        """
        (BETA) Update a Section by ID within the specified Multivariate Test

        Parameters
        ----------
        experiment_id : int
            The ID of the Multivariate Test the requested Section is part of

        section_id : int
            The ID of the Section you want to update

        archived : typing.Optional[bool]
            Whether or not the Section has been archived

        description : typing.Optional[str]
            A short description of this Section

        name : typing.Optional[str]
            The name of this Section

        variations : typing.Optional[typing.Sequence[Variation]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Section
            Successfully updated Section

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sections.update_section(
            experiment_id=1,
            section_id=1,
        )
        """
        _response = self._raw_client.update_section(
            experiment_id,
            section_id,
            archived=archived,
            description=description,
            name=name,
            variations=variations,
            request_options=request_options,
        )
        return _response.data


class AsyncSectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSectionsClient
        """
        return self._raw_client

    async def get_experiment_sections(
        self,
        experiment_id: int,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Section]:
        """
        (BETA) Get a list of all Sections in a Multivariate Test

        Parameters
        ----------
        experiment_id : int
            The Experiment ID of the Multivariate Test you want to get Sections for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Section]
            Return Sections

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sections.get_experiment_sections(
                experiment_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_experiment_sections(
            experiment_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_section(
        self,
        experiment_id_: int,
        *,
        variations: typing.Sequence[Variation],
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        experiment_id: typing.Optional[int] = OMIT,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Section:
        """
        (BETA) Add a new Section to the Multivariate Test specified by `experiment_id`

        Parameters
        ----------
        experiment_id_ : int
            The Experiment ID of the Multivariate Test you want to create a Section in

        variations : typing.Sequence[Variation]

        archived : typing.Optional[bool]
            Whether or not the Section has been archived

        description : typing.Optional[str]
            A short description of this Section

        experiment_id : typing.Optional[int]
            The ID of the Multivariate Test this Section belongs to

        id : typing.Optional[int]
            The ID of this Section

        name : typing.Optional[str]
            The name of this Section

        project_id : typing.Optional[int]
            The ID of the project that this Section belongs to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Section
            Section Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Variation

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sections.create_section(
                experiment_id_=1,
                variations=[
                    Variation(
                        weight=1,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_section(
            experiment_id_,
            variations=variations,
            archived=archived,
            description=description,
            experiment_id=experiment_id,
            id=id,
            name=name,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    async def get_section(
        self, experiment_id: int, section_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Section:
        """
        (BETA) Get metadata for a single Multivariate Test Section

        Parameters
        ----------
        experiment_id : int
            The ID of the Multivariate Test the requested Section is part of

        section_id : int
            The ID of the Section you want to read

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Section
            Return Section info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sections.get_section(
                experiment_id=1,
                section_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_section(experiment_id, section_id, request_options=request_options)
        return _response.data

    async def delete_section(
        self, experiment_id: int, section_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        (BETA) Archive a Section by ID within the specified Multivariate Test

        Parameters
        ----------
        experiment_id : int
            The ID of the Multivariate Test the requested Section is part of

        section_id : int
            The ID of the Section you want to archive within the given Experiment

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
            await client.sections.delete_section(
                experiment_id=1,
                section_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_section(experiment_id, section_id, request_options=request_options)
        return _response.data

    async def update_section(
        self,
        experiment_id: int,
        section_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        variations: typing.Optional[typing.Sequence[Variation]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Section:
        """
        (BETA) Update a Section by ID within the specified Multivariate Test

        Parameters
        ----------
        experiment_id : int
            The ID of the Multivariate Test the requested Section is part of

        section_id : int
            The ID of the Section you want to update

        archived : typing.Optional[bool]
            Whether or not the Section has been archived

        description : typing.Optional[str]
            A short description of this Section

        name : typing.Optional[str]
            The name of this Section

        variations : typing.Optional[typing.Sequence[Variation]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Section
            Successfully updated Section

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sections.update_section(
                experiment_id=1,
                section_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_section(
            experiment_id,
            section_id,
            archived=archived,
            description=description,
            name=name,
            variations=variations,
            request_options=request_options,
        )
        return _response.data
