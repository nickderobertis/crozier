

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawLearnClient, RawLearnClient


OMIT = typing.cast(typing.Any, ...)


class LearnClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLearnClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLearnClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLearnClient
        """
        return self._raw_client

    def get_all_published_courses(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.learn.get_all_published_courses()
        """
        _response = self._raw_client.get_all_published_courses(request_options=request_options)
        return _response.data

    def get_my_enrolled_courses(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.learn.get_my_enrolled_courses()
        """
        _response = self._raw_client.get_my_enrolled_courses(request_options=request_options)
        return _response.data

    def enroll_in_course(
        self, *, course_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        course_id : typing.Optional[int]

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
        client.learn.enroll_in_course()
        """
        _response = self._raw_client.enroll_in_course(course_id=course_id, request_options=request_options)
        return _response.data

    def check_lesson_quiz_answers(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        client.learn.check_lesson_quiz_answers(
            id=1,
        )
        """
        _response = self._raw_client.check_lesson_quiz_answers(id, request_options=request_options)
        return _response.data


class AsyncLearnClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLearnClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLearnClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLearnClient
        """
        return self._raw_client

    async def get_all_published_courses(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.learn.get_all_published_courses()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_published_courses(request_options=request_options)
        return _response.data

    async def get_my_enrolled_courses(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.learn.get_my_enrolled_courses()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_enrolled_courses(request_options=request_options)
        return _response.data

    async def enroll_in_course(
        self, *, course_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        course_id : typing.Optional[int]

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
            await client.learn.enroll_in_course()


        asyncio.run(main())
        """
        _response = await self._raw_client.enroll_in_course(course_id=course_id, request_options=request_options)
        return _response.data

    async def check_lesson_quiz_answers(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            await client.learn.check_lesson_quiz_answers(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_lesson_quiz_answers(id, request_options=request_options)
        return _response.data
