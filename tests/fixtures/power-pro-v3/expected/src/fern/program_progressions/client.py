

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.program_progression import ProgramProgression
from .raw_client import AsyncRawProgramProgressionsClient, RawProgramProgressionsClient
from .types.delete_programs_program_id_progressions_config_id_request_x_admin import (
    DeleteProgramsProgramIdProgressionsConfigIdRequestXAdmin,
)
from .types.post_programs_program_id_progressions_request_x_admin import PostProgramsProgramIdProgressionsRequestXAdmin
from .types.put_programs_program_id_progressions_config_id_request_x_admin import (
    PutProgramsProgramIdProgressionsConfigIdRequestXAdmin,
)


OMIT = typing.cast(typing.Any, ...)


class ProgramProgressionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProgramProgressionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProgramProgressionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProgramProgressionsClient
        """
        return self._raw_client

    def list_progression_configurations_for_a_program(
        self, program_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProgramProgression]:
        """
        Parameters
        ----------
        program_id : str
            Program ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProgramProgression]
            List of program progression configurations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.program_progressions.list_progression_configurations_for_a_program(
            program_id="programId",
        )
        """
        _response = self._raw_client.list_progression_configurations_for_a_program(
            program_id, request_options=request_options
        )
        return _response.data

    def create_a_progression_configuration(
        self,
        program_id: str,
        *,
        progression_id: str,
        admin: typing.Optional[PostProgramsProgramIdProgressionsRequestXAdmin] = None,
        lift_id: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgramProgression:
        """
        Create a new progression configuration for a program (admin only)

        Parameters
        ----------
        program_id : str
            Program ID

        progression_id : str

        admin : typing.Optional[PostProgramsProgramIdProgressionsRequestXAdmin]
            Set to "true" for admin privileges

        lift_id : typing.Optional[str]
            Specific lift (null = all lifts)

        priority : typing.Optional[int]
            Priority when multiple progressions apply

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramProgression
            Program progression created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.program_progressions.create_a_progression_configuration(
            program_id="programId",
            progression_id="progressionId",
        )
        """
        _response = self._raw_client.create_a_progression_configuration(
            program_id,
            progression_id=progression_id,
            admin=admin,
            lift_id=lift_id,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    def get_a_progression_configuration(
        self, program_id: str, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgramProgression:
        """
        Parameters
        ----------
        program_id : str
            Program ID

        config_id : str
            Configuration ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramProgression
            Program progression found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.program_progressions.get_a_progression_configuration(
            program_id="programId",
            config_id="configId",
        )
        """
        _response = self._raw_client.get_a_progression_configuration(
            program_id, config_id, request_options=request_options
        )
        return _response.data

    def update_a_progression_configuration(
        self,
        program_id: str,
        config_id: str,
        *,
        admin: typing.Optional[PutProgramsProgramIdProgressionsConfigIdRequestXAdmin] = None,
        progression_id: typing.Optional[str] = OMIT,
        lift_id: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgramProgression:
        """
        Update a progression configuration (admin only)

        Parameters
        ----------
        program_id : str
            Program ID

        config_id : str
            Configuration ID

        admin : typing.Optional[PutProgramsProgramIdProgressionsConfigIdRequestXAdmin]
            Set to "true" for admin privileges

        progression_id : typing.Optional[str]

        lift_id : typing.Optional[str]

        priority : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramProgression
            Program progression updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.program_progressions.update_a_progression_configuration(
            program_id="programId",
            config_id="configId",
        )
        """
        _response = self._raw_client.update_a_progression_configuration(
            program_id,
            config_id,
            admin=admin,
            progression_id=progression_id,
            lift_id=lift_id,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    def delete_a_progression_configuration(
        self,
        program_id: str,
        config_id: str,
        *,
        admin: typing.Optional[DeleteProgramsProgramIdProgressionsConfigIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a progression configuration (admin only)

        Parameters
        ----------
        program_id : str
            Program ID

        config_id : str
            Configuration ID

        admin : typing.Optional[DeleteProgramsProgramIdProgressionsConfigIdRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.program_progressions.delete_a_progression_configuration(
            program_id="programId",
            config_id="configId",
        )
        """
        _response = self._raw_client.delete_a_progression_configuration(
            program_id, config_id, admin=admin, request_options=request_options
        )
        return _response.data


class AsyncProgramProgressionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProgramProgressionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProgramProgressionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProgramProgressionsClient
        """
        return self._raw_client

    async def list_progression_configurations_for_a_program(
        self, program_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ProgramProgression]:
        """
        Parameters
        ----------
        program_id : str
            Program ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProgramProgression]
            List of program progression configurations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.program_progressions.list_progression_configurations_for_a_program(
                program_id="programId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_progression_configurations_for_a_program(
            program_id, request_options=request_options
        )
        return _response.data

    async def create_a_progression_configuration(
        self,
        program_id: str,
        *,
        progression_id: str,
        admin: typing.Optional[PostProgramsProgramIdProgressionsRequestXAdmin] = None,
        lift_id: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgramProgression:
        """
        Create a new progression configuration for a program (admin only)

        Parameters
        ----------
        program_id : str
            Program ID

        progression_id : str

        admin : typing.Optional[PostProgramsProgramIdProgressionsRequestXAdmin]
            Set to "true" for admin privileges

        lift_id : typing.Optional[str]
            Specific lift (null = all lifts)

        priority : typing.Optional[int]
            Priority when multiple progressions apply

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramProgression
            Program progression created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.program_progressions.create_a_progression_configuration(
                program_id="programId",
                progression_id="progressionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_progression_configuration(
            program_id,
            progression_id=progression_id,
            admin=admin,
            lift_id=lift_id,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    async def get_a_progression_configuration(
        self, program_id: str, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgramProgression:
        """
        Parameters
        ----------
        program_id : str
            Program ID

        config_id : str
            Configuration ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramProgression
            Program progression found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.program_progressions.get_a_progression_configuration(
                program_id="programId",
                config_id="configId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_progression_configuration(
            program_id, config_id, request_options=request_options
        )
        return _response.data

    async def update_a_progression_configuration(
        self,
        program_id: str,
        config_id: str,
        *,
        admin: typing.Optional[PutProgramsProgramIdProgressionsConfigIdRequestXAdmin] = None,
        progression_id: typing.Optional[str] = OMIT,
        lift_id: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgramProgression:
        """
        Update a progression configuration (admin only)

        Parameters
        ----------
        program_id : str
            Program ID

        config_id : str
            Configuration ID

        admin : typing.Optional[PutProgramsProgramIdProgressionsConfigIdRequestXAdmin]
            Set to "true" for admin privileges

        progression_id : typing.Optional[str]

        lift_id : typing.Optional[str]

        priority : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramProgression
            Program progression updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.program_progressions.update_a_progression_configuration(
                program_id="programId",
                config_id="configId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_progression_configuration(
            program_id,
            config_id,
            admin=admin,
            progression_id=progression_id,
            lift_id=lift_id,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_progression_configuration(
        self,
        program_id: str,
        config_id: str,
        *,
        admin: typing.Optional[DeleteProgramsProgramIdProgressionsConfigIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a progression configuration (admin only)

        Parameters
        ----------
        program_id : str
            Program ID

        config_id : str
            Configuration ID

        admin : typing.Optional[DeleteProgramsProgramIdProgressionsConfigIdRequestXAdmin]
            Set to "true" for admin privileges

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
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.program_progressions.delete_a_progression_configuration(
                program_id="programId",
                config_id="configId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_progression_configuration(
            program_id, config_id, admin=admin, request_options=request_options
        )
        return _response.data
