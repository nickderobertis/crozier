

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.lab_detail import LabDetail
from ..types.lab_list_response import LabListResponse
from .raw_client import AsyncRawLabsClient, RawLabsClient
from .types.get_labs_request_difficulty import GetLabsRequestDifficulty


class LabsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLabsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLabsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLabsClient
        """
        return self._raw_client

    def get_labs(
        self,
        *,
        category: typing.Optional[str] = None,
        difficulty: typing.Optional[GetLabsRequestDifficulty] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LabListResponse:
        """
        Retorna el catálogo completo de laboratorios. Permite filtrar por categoría
        de vulnerabilidad OWASP y por nivel de dificultad.

        Parameters
        ----------
        category : typing.Optional[str]
            Filtrar por categoría OWASP (e.g. injection, xss, broken-auth)

        difficulty : typing.Optional[GetLabsRequestDifficulty]
            Filtrar por nivel de dificultad

        page : typing.Optional[int]
            Número de página para paginación

        limit : typing.Optional[int]
            Cantidad de resultados por página

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabListResponse
            Lista de laboratorios

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.labs.get_labs(
            category="injection",
        )
        """
        _response = self._raw_client.get_labs(
            category=category, difficulty=difficulty, page=page, limit=limit, request_options=request_options
        )
        return _response.data

    def get_lab_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> LabDetail:
        """
        Retorna el detalle completo de un laboratorio, incluyendo la descripción
        de la vulnerabilidad, el fragmento de código vulnerable y las actividades
        interactivas asociadas.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabDetail
            Detalle del laboratorio

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.labs.get_lab_by_id(
            id="lab-001",
        )
        """
        _response = self._raw_client.get_lab_by_id(id, request_options=request_options)
        return _response.data


class AsyncLabsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLabsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLabsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLabsClient
        """
        return self._raw_client

    async def get_labs(
        self,
        *,
        category: typing.Optional[str] = None,
        difficulty: typing.Optional[GetLabsRequestDifficulty] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LabListResponse:
        """
        Retorna el catálogo completo de laboratorios. Permite filtrar por categoría
        de vulnerabilidad OWASP y por nivel de dificultad.

        Parameters
        ----------
        category : typing.Optional[str]
            Filtrar por categoría OWASP (e.g. injection, xss, broken-auth)

        difficulty : typing.Optional[GetLabsRequestDifficulty]
            Filtrar por nivel de dificultad

        page : typing.Optional[int]
            Número de página para paginación

        limit : typing.Optional[int]
            Cantidad de resultados por página

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabListResponse
            Lista de laboratorios

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.labs.get_labs(
                category="injection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_labs(
            category=category, difficulty=difficulty, page=page, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_lab_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> LabDetail:
        """
        Retorna el detalle completo de un laboratorio, incluyendo la descripción
        de la vulnerabilidad, el fragmento de código vulnerable y las actividades
        interactivas asociadas.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabDetail
            Detalle del laboratorio

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.labs.get_lab_by_id(
                id="lab-001",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_lab_by_id(id, request_options=request_options)
        return _response.data
