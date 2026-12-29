

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.activity_create_request import ActivityCreateRequest
from ..types.lab_detail import LabDetail
from ..types.metrics_response import MetricsResponse
from .raw_client import AsyncRawAdminClient, RawAdminClient
from .types.lab_create_request_difficulty import LabCreateRequestDifficulty
from .types.lab_update_request_difficulty import LabUpdateRequestDifficulty


OMIT = typing.cast(typing.Any, ...)


class AdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAdminClient
        """
        return self._raw_client

    def create_lab(
        self,
        *,
        title: str,
        description: str,
        category: str,
        owasp_ref: str,
        difficulty: LabCreateRequestDifficulty,
        points: int,
        theory: str,
        vulnerable_code: str,
        vulnerability_id: str,
        activities: typing.Sequence[ActivityCreateRequest],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LabDetail:
        """
        Permite al administrador crear un nuevo laboratorio con su vulnerabilidad,
        fragmento de código y actividades asociadas. Requiere rol `admin`.

        Parameters
        ----------
        title : str

        description : str

        category : str

        owasp_ref : str

        difficulty : LabCreateRequestDifficulty

        points : int

        theory : str

        vulnerable_code : str

        vulnerability_id : str

        activities : typing.Sequence[ActivityCreateRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabDetail
            Laboratorio creado exitosamente

        Examples
        --------
        from fern.admin import LabCreateRequestDifficulty

        from fern import (
            ActivityCreateRequest,
            ActivityCreateRequestType,
            ActivityCreateRequestValidationStrategy,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin.create_lab(
            title="XSS Reflejado en campo de búsqueda",
            description="Aprende a identificar y prevenir Cross-Site Scripting en parámetros de URL.",
            category="xss",
            owasp_ref="A03:2021",
            difficulty=LabCreateRequestDifficulty.BEGINNER,
            points=150,
            theory="XSS ocurre cuando scripts maliciosos son inyectados en páginas web vistas por otros usuarios...",
            vulnerable_code="document.getElementById('result').innerHTML = userInput;",
            vulnerability_id="vuln-xss",
            activities=[
                ActivityCreateRequest(
                    type=ActivityCreateRequestType.MULTIPLE_CHOICE,
                    question="¿Qué función usarías para sanitizar la salida en el navegador?",
                    correct_answer="textContent",
                    validation_strategy=ActivityCreateRequestValidationStrategy.EXACT_MATCH,
                )
            ],
        )
        """
        _response = self._raw_client.create_lab(
            title=title,
            description=description,
            category=category,
            owasp_ref=owasp_ref,
            difficulty=difficulty,
            points=points,
            theory=theory,
            vulnerable_code=vulnerable_code,
            vulnerability_id=vulnerability_id,
            activities=activities,
            request_options=request_options,
        )
        return _response.data

    def get_lab_by_id_for_admin(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> LabDetail:
        """
        Retorna el detalle completo de un laboratorio, incluyendo las respuestas correctas de sus actividades. Requiere rol `admin`.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabDetail
            Detalle del laboratorio para administrador

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin.get_lab_by_id_for_admin(
            id="lab-001",
        )
        """
        _response = self._raw_client.get_lab_by_id_for_admin(id, request_options=request_options)
        return _response.data

    def update_lab(
        self,
        id: str,
        *,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        owasp_ref: typing.Optional[str] = OMIT,
        difficulty: typing.Optional[LabUpdateRequestDifficulty] = OMIT,
        points: typing.Optional[int] = OMIT,
        theory: typing.Optional[str] = OMIT,
        vulnerable_code: typing.Optional[str] = OMIT,
        activities: typing.Optional[typing.Sequence[ActivityCreateRequest]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LabDetail:
        """
        Actualiza los datos de un laboratorio existente. Requiere rol `admin`.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        title : typing.Optional[str]

        description : typing.Optional[str]

        category : typing.Optional[str]

        owasp_ref : typing.Optional[str]

        difficulty : typing.Optional[LabUpdateRequestDifficulty]

        points : typing.Optional[int]

        theory : typing.Optional[str]

        vulnerable_code : typing.Optional[str]

        activities : typing.Optional[typing.Sequence[ActivityCreateRequest]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabDetail
            Laboratorio actualizado exitosamente

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin.update_lab(
            id="lab-001",
        )
        """
        _response = self._raw_client.update_lab(
            id,
            title=title,
            description=description,
            category=category,
            owasp_ref=owasp_ref,
            difficulty=difficulty,
            points=points,
            theory=theory,
            vulnerable_code=vulnerable_code,
            activities=activities,
            request_options=request_options,
        )
        return _response.data

    def delete_lab(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Elimina un laboratorio del catálogo. Requiere rol `admin`.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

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
        client.admin.delete_lab(
            id="lab-001",
        )
        """
        _response = self._raw_client.delete_lab(id, request_options=request_options)
        return _response.data

    def get_metrics(self, *, request_options: typing.Optional[RequestOptions] = None) -> MetricsResponse:
        """
        Retorna métricas generales de la plataforma: total de usuarios registrados,
        laboratorios completados, intentos realizados y laboratorios más populares.
        Requiere rol `admin`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsResponse
            Métricas generales de la plataforma

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin.get_metrics()
        """
        _response = self._raw_client.get_metrics(request_options=request_options)
        return _response.data


class AsyncAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAdminClient
        """
        return self._raw_client

    async def create_lab(
        self,
        *,
        title: str,
        description: str,
        category: str,
        owasp_ref: str,
        difficulty: LabCreateRequestDifficulty,
        points: int,
        theory: str,
        vulnerable_code: str,
        vulnerability_id: str,
        activities: typing.Sequence[ActivityCreateRequest],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LabDetail:
        """
        Permite al administrador crear un nuevo laboratorio con su vulnerabilidad,
        fragmento de código y actividades asociadas. Requiere rol `admin`.

        Parameters
        ----------
        title : str

        description : str

        category : str

        owasp_ref : str

        difficulty : LabCreateRequestDifficulty

        points : int

        theory : str

        vulnerable_code : str

        vulnerability_id : str

        activities : typing.Sequence[ActivityCreateRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabDetail
            Laboratorio creado exitosamente

        Examples
        --------
        import asyncio

        from fern.admin import LabCreateRequestDifficulty

        from fern import (
            ActivityCreateRequest,
            ActivityCreateRequestType,
            ActivityCreateRequestValidationStrategy,
            AsyncFernApi,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin.create_lab(
                title="XSS Reflejado en campo de búsqueda",
                description="Aprende a identificar y prevenir Cross-Site Scripting en parámetros de URL.",
                category="xss",
                owasp_ref="A03:2021",
                difficulty=LabCreateRequestDifficulty.BEGINNER,
                points=150,
                theory="XSS ocurre cuando scripts maliciosos son inyectados en páginas web vistas por otros usuarios...",
                vulnerable_code="document.getElementById('result').innerHTML = userInput;",
                vulnerability_id="vuln-xss",
                activities=[
                    ActivityCreateRequest(
                        type=ActivityCreateRequestType.MULTIPLE_CHOICE,
                        question="¿Qué función usarías para sanitizar la salida en el navegador?",
                        correct_answer="textContent",
                        validation_strategy=ActivityCreateRequestValidationStrategy.EXACT_MATCH,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_lab(
            title=title,
            description=description,
            category=category,
            owasp_ref=owasp_ref,
            difficulty=difficulty,
            points=points,
            theory=theory,
            vulnerable_code=vulnerable_code,
            vulnerability_id=vulnerability_id,
            activities=activities,
            request_options=request_options,
        )
        return _response.data

    async def get_lab_by_id_for_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LabDetail:
        """
        Retorna el detalle completo de un laboratorio, incluyendo las respuestas correctas de sus actividades. Requiere rol `admin`.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabDetail
            Detalle del laboratorio para administrador

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin.get_lab_by_id_for_admin(
                id="lab-001",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_lab_by_id_for_admin(id, request_options=request_options)
        return _response.data

    async def update_lab(
        self,
        id: str,
        *,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        owasp_ref: typing.Optional[str] = OMIT,
        difficulty: typing.Optional[LabUpdateRequestDifficulty] = OMIT,
        points: typing.Optional[int] = OMIT,
        theory: typing.Optional[str] = OMIT,
        vulnerable_code: typing.Optional[str] = OMIT,
        activities: typing.Optional[typing.Sequence[ActivityCreateRequest]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LabDetail:
        """
        Actualiza los datos de un laboratorio existente. Requiere rol `admin`.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        title : typing.Optional[str]

        description : typing.Optional[str]

        category : typing.Optional[str]

        owasp_ref : typing.Optional[str]

        difficulty : typing.Optional[LabUpdateRequestDifficulty]

        points : typing.Optional[int]

        theory : typing.Optional[str]

        vulnerable_code : typing.Optional[str]

        activities : typing.Optional[typing.Sequence[ActivityCreateRequest]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LabDetail
            Laboratorio actualizado exitosamente

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin.update_lab(
                id="lab-001",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_lab(
            id,
            title=title,
            description=description,
            category=category,
            owasp_ref=owasp_ref,
            difficulty=difficulty,
            points=points,
            theory=theory,
            vulnerable_code=vulnerable_code,
            activities=activities,
            request_options=request_options,
        )
        return _response.data

    async def delete_lab(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Elimina un laboratorio del catálogo. Requiere rol `admin`.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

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
            await client.admin.delete_lab(
                id="lab-001",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_lab(id, request_options=request_options)
        return _response.data

    async def get_metrics(self, *, request_options: typing.Optional[RequestOptions] = None) -> MetricsResponse:
        """
        Retorna métricas generales de la plataforma: total de usuarios registrados,
        laboratorios completados, intentos realizados y laboratorios más populares.
        Requiere rol `admin`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsResponse
            Métricas generales de la plataforma

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin.get_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_metrics(request_options=request_options)
        return _response.data
