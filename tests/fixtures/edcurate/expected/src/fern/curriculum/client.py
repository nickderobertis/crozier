

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.country_option import CountryOption
from ..types.grade_option import GradeOption
from .raw_client import AsyncRawCurriculumClient, RawCurriculumClient


class CurriculumClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCurriculumClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCurriculumClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCurriculumClient
        """
        return self._raw_client

    def get_countries(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[CountryOption]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CountryOption]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.curriculum.get_countries()
        """
        _response = self._raw_client.get_countries(request_options=request_options)
        return _response.data

    def get_subjects(
        self, *, country: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        country : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.curriculum.get_subjects(
            country="country",
        )
        """
        _response = self._raw_client.get_subjects(country=country, request_options=request_options)
        return _response.data

    def get_frameworks(
        self,
        *,
        country: str,
        subject: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        country : str

        subject : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.curriculum.get_frameworks(
            country="country",
        )
        """
        _response = self._raw_client.get_frameworks(country=country, subject=subject, request_options=request_options)
        return _response.data

    def get_grades(
        self,
        *,
        country: str,
        framework: str,
        subject: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GradeOption]:
        """
        Parameters
        ----------
        country : str

        framework : str

        subject : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GradeOption]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.curriculum.get_grades(
            country="country",
            framework="framework",
        )
        """
        _response = self._raw_client.get_grades(
            country=country, framework=framework, subject=subject, request_options=request_options
        )
        return _response.data


class AsyncCurriculumClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCurriculumClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCurriculumClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCurriculumClient
        """
        return self._raw_client

    async def get_countries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CountryOption]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CountryOption]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.curriculum.get_countries()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_countries(request_options=request_options)
        return _response.data

    async def get_subjects(
        self, *, country: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        country : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.curriculum.get_subjects(
                country="country",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_subjects(country=country, request_options=request_options)
        return _response.data

    async def get_frameworks(
        self,
        *,
        country: str,
        subject: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        country : str

        subject : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.curriculum.get_frameworks(
                country="country",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_frameworks(
            country=country, subject=subject, request_options=request_options
        )
        return _response.data

    async def get_grades(
        self,
        *,
        country: str,
        framework: str,
        subject: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GradeOption]:
        """
        Parameters
        ----------
        country : str

        framework : str

        subject : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GradeOption]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.curriculum.get_grades(
                country="country",
                framework="framework",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_grades(
            country=country, framework=framework, subject=subject, request_options=request_options
        )
        return _response.data
