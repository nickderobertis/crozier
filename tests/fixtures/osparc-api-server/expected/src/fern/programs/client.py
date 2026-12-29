

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.job import Job
from ..types.page_program import PageProgram
from ..types.program import Program
from .raw_client import AsyncRawProgramsClient, RawProgramsClient


OMIT = typing.cast(typing.Any, ...)


class ProgramsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProgramsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProgramsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProgramsClient
        """
        return self._raw_client

    def list_programs(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageProgram:
        """
        Lists the latest of all available programs

        New in *version 0.10*

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageProgram
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.programs.list_programs()
        """
        _response = self._raw_client.list_programs(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    def list_program_history(
        self,
        program_key: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageProgram:
        """
        Lists the latest of all available programs

        New in *version 0.10*

        Parameters
        ----------
        program_key : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageProgram
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.programs.list_program_history(
            program_key="program_key",
        )
        """
        _response = self._raw_client.list_program_history(
            program_key, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def get_program_release(
        self, program_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Program:
        """
        Gets a specific release of a solver

        Parameters
        ----------
        program_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Program
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.programs.get_program_release(
            program_key="program_key",
            version="version",
        )
        """
        _response = self._raw_client.get_program_release(program_key, version, request_options=request_options)
        return _response.data

    def create_program_job(
        self,
        program_key: str,
        version: str,
        *,
        simcore_parent_project_uuid: typing.Optional[str] = None,
        simcore_parent_node_id: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Job:
        """
        Creates a program job

        Parameters
        ----------
        program_key : str

        version : str

        simcore_parent_project_uuid : typing.Optional[str]

        simcore_parent_node_id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Job
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.programs.create_program_job(
            program_key="program_key",
            version="version",
        )
        """
        _response = self._raw_client.create_program_job(
            program_key,
            version,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            name=name,
            description=description,
            request_options=request_options,
        )
        return _response.data


class AsyncProgramsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProgramsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProgramsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProgramsClient
        """
        return self._raw_client

    async def list_programs(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageProgram:
        """
        Lists the latest of all available programs

        New in *version 0.10*

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageProgram
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.programs.list_programs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_programs(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    async def list_program_history(
        self,
        program_key: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageProgram:
        """
        Lists the latest of all available programs

        New in *version 0.10*

        Parameters
        ----------
        program_key : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageProgram
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.programs.list_program_history(
                program_key="program_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_program_history(
            program_key, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def get_program_release(
        self, program_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Program:
        """
        Gets a specific release of a solver

        Parameters
        ----------
        program_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Program
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.programs.get_program_release(
                program_key="program_key",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_program_release(program_key, version, request_options=request_options)
        return _response.data

    async def create_program_job(
        self,
        program_key: str,
        version: str,
        *,
        simcore_parent_project_uuid: typing.Optional[str] = None,
        simcore_parent_node_id: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Job:
        """
        Creates a program job

        Parameters
        ----------
        program_key : str

        version : str

        simcore_parent_project_uuid : typing.Optional[str]

        simcore_parent_node_id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Job
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.programs.create_program_job(
                program_key="program_key",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_program_job(
            program_key,
            version,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            name=name,
            description=description,
            request_options=request_options,
        )
        return _response.data
