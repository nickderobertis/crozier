

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.submit_response import SubmitResponse
from .raw_client import AsyncRawResolutionClient, RawResolutionClient
from .types.submit_request_answer import SubmitRequestAnswer


OMIT = typing.cast(typing.Any, ...)


class ResolutionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawResolutionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawResolutionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawResolutionClient
        """
        return self._raw_client

    def submit_lab_answer(
        self,
        id: str,
        activity_id_path_param: str,
        *,
        activity_id: str,
        answer: SubmitRequestAnswer,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubmitResponse:
        """
        Valiga la respuesta del estudiante para una actividad del laboratorio.
        El sistema puede utilizar coincidencia exacta, lista de respuestas válidas
        o validación por palabras clave. Retorna retroalimentación inmediata y
        actualiza el puntaje del usuario.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        activity_id_path_param : str
            Identificador único de la actividad

        activity_id : str

        answer : SubmitRequestAnswer
            Respuesta del estudiante (string, índice de opción o lista de strings).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubmitResponse
            Resultado de la validación con retroalimentación

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.resolution.submit_lab_answer(
            id="lab-001",
            activity_id_path_param="act-001",
            activity_id="act-001",
            answer="parameterized_query",
        )
        """
        _response = self._raw_client.submit_lab_answer(
            id, activity_id_path_param, activity_id=activity_id, answer=answer, request_options=request_options
        )
        return _response.data


class AsyncResolutionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawResolutionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawResolutionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawResolutionClient
        """
        return self._raw_client

    async def submit_lab_answer(
        self,
        id: str,
        activity_id_path_param: str,
        *,
        activity_id: str,
        answer: SubmitRequestAnswer,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubmitResponse:
        """
        Valiga la respuesta del estudiante para una actividad del laboratorio.
        El sistema puede utilizar coincidencia exacta, lista de respuestas válidas
        o validación por palabras clave. Retorna retroalimentación inmediata y
        actualiza el puntaje del usuario.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        activity_id_path_param : str
            Identificador único de la actividad

        activity_id : str

        answer : SubmitRequestAnswer
            Respuesta del estudiante (string, índice de opción o lista de strings).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubmitResponse
            Resultado de la validación con retroalimentación

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resolution.submit_lab_answer(
                id="lab-001",
                activity_id_path_param="act-001",
                activity_id="act-001",
                answer="parameterized_query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_lab_answer(
            id, activity_id_path_param, activity_id=activity_id, answer=answer, request_options=request_options
        )
        return _response.data
