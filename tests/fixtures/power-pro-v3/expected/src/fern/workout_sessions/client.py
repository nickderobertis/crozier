

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.workout_session_data_response import WorkoutSessionDataResponse
from ..types.workout_session_list_response import WorkoutSessionListResponse
from .raw_client import AsyncRawWorkoutSessionsClient, RawWorkoutSessionsClient
from .types.get_users_user_id_workouts_request_status import GetUsersUserIdWorkoutsRequestStatus


class WorkoutSessionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkoutSessionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkoutSessionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkoutSessionsClient
        """
        return self._raw_client

    def list_users_workout_history(
        self,
        user_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        status: typing.Optional[GetUsersUserIdWorkoutsRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkoutSessionListResponse:
        """
        List a user's workout sessions with pagination (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        limit : typing.Optional[int]
            Number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        status : typing.Optional[GetUsersUserIdWorkoutsRequestStatus]
            Filter by workout session status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionListResponse
            List of workout sessions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.workout_sessions.list_users_workout_history(
            user_id="userId",
        )
        """
        _response = self._raw_client.list_users_workout_history(
            user_id, limit=limit, offset=offset, status=status, request_options=request_options
        )
        return _response.data

    def get_current_in_progress_workout(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkoutSessionDataResponse:
        """
        Get the user's current in-progress workout session if any (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionDataResponse
            Current workout session

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.workout_sessions.get_current_in_progress_workout(
            user_id="userId",
        )
        """
        _response = self._raw_client.get_current_in_progress_workout(user_id, request_options=request_options)
        return _response.data

    def start_a_workout_session(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkoutSessionDataResponse:
        """
        Start a new workout session for the authenticated user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionDataResponse
            Workout session started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.workout_sessions.start_a_workout_session()
        """
        _response = self._raw_client.start_a_workout_session(request_options=request_options)
        return _response.data

    def get_workout_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkoutSessionDataResponse:
        """
        Get a workout session by ID (owner/admin only)

        Parameters
        ----------
        id : str
            Workout session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionDataResponse
            Workout session details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.workout_sessions.get_workout_session(
            id="id",
        )
        """
        _response = self._raw_client.get_workout_session(id, request_options=request_options)
        return _response.data

    def finish_workout_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkoutSessionDataResponse:
        """
        Complete a workout session (owner/admin only)

        Parameters
        ----------
        id : str
            Workout session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionDataResponse
            Workout session completed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.workout_sessions.finish_workout_session(
            id="id",
        )
        """
        _response = self._raw_client.finish_workout_session(id, request_options=request_options)
        return _response.data

    def abandon_workout_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkoutSessionDataResponse:
        """
        Abandon a workout session (owner/admin only)

        Parameters
        ----------
        id : str
            Workout session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionDataResponse
            Workout session abandoned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.workout_sessions.abandon_workout_session(
            id="id",
        )
        """
        _response = self._raw_client.abandon_workout_session(id, request_options=request_options)
        return _response.data


class AsyncWorkoutSessionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkoutSessionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkoutSessionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkoutSessionsClient
        """
        return self._raw_client

    async def list_users_workout_history(
        self,
        user_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        status: typing.Optional[GetUsersUserIdWorkoutsRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkoutSessionListResponse:
        """
        List a user's workout sessions with pagination (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        limit : typing.Optional[int]
            Number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        status : typing.Optional[GetUsersUserIdWorkoutsRequestStatus]
            Filter by workout session status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionListResponse
            List of workout sessions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workout_sessions.list_users_workout_history(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_users_workout_history(
            user_id, limit=limit, offset=offset, status=status, request_options=request_options
        )
        return _response.data

    async def get_current_in_progress_workout(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkoutSessionDataResponse:
        """
        Get the user's current in-progress workout session if any (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionDataResponse
            Current workout session

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workout_sessions.get_current_in_progress_workout(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_in_progress_workout(user_id, request_options=request_options)
        return _response.data

    async def start_a_workout_session(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkoutSessionDataResponse:
        """
        Start a new workout session for the authenticated user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionDataResponse
            Workout session started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workout_sessions.start_a_workout_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.start_a_workout_session(request_options=request_options)
        return _response.data

    async def get_workout_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkoutSessionDataResponse:
        """
        Get a workout session by ID (owner/admin only)

        Parameters
        ----------
        id : str
            Workout session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionDataResponse
            Workout session details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workout_sessions.get_workout_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workout_session(id, request_options=request_options)
        return _response.data

    async def finish_workout_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkoutSessionDataResponse:
        """
        Complete a workout session (owner/admin only)

        Parameters
        ----------
        id : str
            Workout session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionDataResponse
            Workout session completed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workout_sessions.finish_workout_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.finish_workout_session(id, request_options=request_options)
        return _response.data

    async def abandon_workout_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkoutSessionDataResponse:
        """
        Abandon a workout session (owner/admin only)

        Parameters
        ----------
        id : str
            Workout session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkoutSessionDataResponse
            Workout session abandoned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workout_sessions.abandon_workout_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.abandon_workout_session(id, request_options=request_options)
        return _response.data
