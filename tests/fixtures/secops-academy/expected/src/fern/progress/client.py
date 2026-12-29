

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.badges_response import BadgesResponse
from ..types.history_response import HistoryResponse
from ..types.user_progress import UserProgress
from .raw_client import AsyncRawProgressClient, RawProgressClient


class ProgressClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProgressClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProgressClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProgressClient
        """
        return self._raw_client

    def get_user_progress(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserProgress:
        """
        Retorna el progreso general del estudiante: puntaje acumulado, porcentaje
        de avance, laboratorios completados y puntos de defensa obtenidos.

        Parameters
        ----------
        user_id : str
            Identificador único del usuario

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserProgress
            Progreso del usuario

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.progress.get_user_progress(
            user_id="user-42",
        )
        """
        _response = self._raw_client.get_user_progress(user_id, request_options=request_options)
        return _response.data

    def get_user_history(
        self,
        user_id: str,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HistoryResponse:
        """
        Retorna el historial completo de intentos realizados por el usuario,
        incluyendo fecha, laboratorio, respuesta enviada y resultado obtenido.

        Parameters
        ----------
        user_id : str
            Identificador único del usuario

        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HistoryResponse
            Historial de intentos del usuario

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.progress.get_user_history(
            user_id="user-42",
        )
        """
        _response = self._raw_client.get_user_history(user_id, page=page, limit=limit, request_options=request_options)
        return _response.data

    def get_user_badges(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BadgesResponse:
        """
        Retorna las insignias (badges) que el usuario ha desbloqueado al completar
        categorías específicas de vulnerabilidades.

        Parameters
        ----------
        user_id : str
            Identificador único del usuario

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BadgesResponse
            Lista de insignias del usuario

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.progress.get_user_badges(
            user_id="user-42",
        )
        """
        _response = self._raw_client.get_user_badges(user_id, request_options=request_options)
        return _response.data


class AsyncProgressClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProgressClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProgressClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProgressClient
        """
        return self._raw_client

    async def get_user_progress(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserProgress:
        """
        Retorna el progreso general del estudiante: puntaje acumulado, porcentaje
        de avance, laboratorios completados y puntos de defensa obtenidos.

        Parameters
        ----------
        user_id : str
            Identificador único del usuario

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserProgress
            Progreso del usuario

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.progress.get_user_progress(
                user_id="user-42",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_progress(user_id, request_options=request_options)
        return _response.data

    async def get_user_history(
        self,
        user_id: str,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HistoryResponse:
        """
        Retorna el historial completo de intentos realizados por el usuario,
        incluyendo fecha, laboratorio, respuesta enviada y resultado obtenido.

        Parameters
        ----------
        user_id : str
            Identificador único del usuario

        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HistoryResponse
            Historial de intentos del usuario

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.progress.get_user_history(
                user_id="user-42",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_history(
            user_id, page=page, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_user_badges(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BadgesResponse:
        """
        Retorna las insignias (badges) que el usuario ha desbloqueado al completar
        categorías específicas de vulnerabilidades.

        Parameters
        ----------
        user_id : str
            Identificador único del usuario

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BadgesResponse
            Lista de insignias del usuario

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.progress.get_user_badges(
                user_id="user-42",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_badges(user_id, request_options=request_options)
        return _response.data
