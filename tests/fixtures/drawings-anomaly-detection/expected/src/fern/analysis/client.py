

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.analysis_history_response import AnalysisHistoryResponse
from ..types.analysis_result_response import AnalysisResultResponse
from ..types.batch_analysis_response import BatchAnalysisResponse
from .raw_client import AsyncRawAnalysisClient, RawAnalysisClient


OMIT = typing.cast(typing.Any, ...)


class AnalysisClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAnalysisClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAnalysisClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAnalysisClient
        """
        return self._raw_client

    def analyze_drawing(
        self,
        drawing_id_path_param: int,
        *,
        drawing_id: int,
        force_reanalysis: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnalysisResultResponse:
        """
        Analyze specific drawing for anomalies.

        This endpoint performs anomaly detection on a single drawing,
        generating embeddings, computing anomaly scores, and providing
        interpretability results if the drawing is flagged as anomalous.

        Parameters
        ----------
        drawing_id_path_param : int

        drawing_id : int
            ID of the drawing to analyze

        force_reanalysis : typing.Optional[bool]
            Force re-analysis even if results exist

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisResultResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.analysis.analyze_drawing(
            drawing_id_path_param=1,
            drawing_id=1,
        )
        """
        _response = self._raw_client.analyze_drawing(
            drawing_id_path_param,
            drawing_id=drawing_id,
            force_reanalysis=force_reanalysis,
            request_options=request_options,
        )
        return _response.data

    def batch_analyze(
        self,
        *,
        drawing_ids: typing.Sequence[int],
        force_reanalysis: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Batch analyze multiple drawings.

        This endpoint accepts a list of drawing IDs and processes them
        in the background, returning a batch ID for progress tracking.

        Parameters
        ----------
        drawing_ids : typing.Sequence[int]
            List of drawing IDs to analyze

        force_reanalysis : typing.Optional[bool]
            Force re-analysis even if results exist

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.analysis.batch_analyze(
            drawing_ids=[1],
        )
        """
        _response = self._raw_client.batch_analyze(
            drawing_ids=drawing_ids, force_reanalysis=force_reanalysis, request_options=request_options
        )
        return _response.data

    def get_batch_progress(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BatchAnalysisResponse:
        """
        Get progress of batch analysis.

        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchAnalysisResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.analysis.get_batch_progress(
            batch_id="batch_id",
        )
        """
        _response = self._raw_client.get_batch_progress(batch_id, request_options=request_options)
        return _response.data

    def get_drawing_analyses(
        self,
        drawing_id: int,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnalysisHistoryResponse:
        """
        Get all analyses for a specific drawing.

        This endpoint returns the analysis history for a drawing,
        ordered by most recent first.

        Parameters
        ----------
        drawing_id : int

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisHistoryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.analysis.get_drawing_analyses(
            drawing_id=1,
        )
        """
        _response = self._raw_client.get_drawing_analyses(drawing_id, limit=limit, request_options=request_options)
        return _response.data

    def generate_embedding(
        self, drawing_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Generate embedding for a drawing without requiring a trained model.

        This endpoint is used during the training phase to generate embeddings
        for all drawings before training the autoencoder models.

        Parameters
        ----------
        drawing_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.analysis.generate_embedding(
            drawing_id=1,
        )
        """
        _response = self._raw_client.generate_embedding(drawing_id, request_options=request_options)
        return _response.data

    def get_analysis_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get dashboard statistics for analyses and drawings.

        This endpoint provides comprehensive statistics for the dashboard
        including drawing counts, analysis results, and model status.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.analysis.get_analysis_stats()
        """
        _response = self._raw_client.get_analysis_stats(request_options=request_options)
        return _response.data

    def get_analysis_result(
        self, analysis_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AnalysisResultResponse:
        """
        Get analysis results by analysis ID.

        This endpoint retrieves a complete analysis result including
        the drawing information, anomaly analysis, and interpretability
        results if available.

        Parameters
        ----------
        analysis_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisResultResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.analysis.get_analysis_result(
            analysis_id=1,
        )
        """
        _response = self._raw_client.get_analysis_result(analysis_id, request_options=request_options)
        return _response.data


class AsyncAnalysisClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAnalysisClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAnalysisClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAnalysisClient
        """
        return self._raw_client

    async def analyze_drawing(
        self,
        drawing_id_path_param: int,
        *,
        drawing_id: int,
        force_reanalysis: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnalysisResultResponse:
        """
        Analyze specific drawing for anomalies.

        This endpoint performs anomaly detection on a single drawing,
        generating embeddings, computing anomaly scores, and providing
        interpretability results if the drawing is flagged as anomalous.

        Parameters
        ----------
        drawing_id_path_param : int

        drawing_id : int
            ID of the drawing to analyze

        force_reanalysis : typing.Optional[bool]
            Force re-analysis even if results exist

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisResultResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.analysis.analyze_drawing(
                drawing_id_path_param=1,
                drawing_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_drawing(
            drawing_id_path_param,
            drawing_id=drawing_id,
            force_reanalysis=force_reanalysis,
            request_options=request_options,
        )
        return _response.data

    async def batch_analyze(
        self,
        *,
        drawing_ids: typing.Sequence[int],
        force_reanalysis: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Batch analyze multiple drawings.

        This endpoint accepts a list of drawing IDs and processes them
        in the background, returning a batch ID for progress tracking.

        Parameters
        ----------
        drawing_ids : typing.Sequence[int]
            List of drawing IDs to analyze

        force_reanalysis : typing.Optional[bool]
            Force re-analysis even if results exist

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.analysis.batch_analyze(
                drawing_ids=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_analyze(
            drawing_ids=drawing_ids, force_reanalysis=force_reanalysis, request_options=request_options
        )
        return _response.data

    async def get_batch_progress(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BatchAnalysisResponse:
        """
        Get progress of batch analysis.

        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchAnalysisResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.analysis.get_batch_progress(
                batch_id="batch_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_batch_progress(batch_id, request_options=request_options)
        return _response.data

    async def get_drawing_analyses(
        self,
        drawing_id: int,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnalysisHistoryResponse:
        """
        Get all analyses for a specific drawing.

        This endpoint returns the analysis history for a drawing,
        ordered by most recent first.

        Parameters
        ----------
        drawing_id : int

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisHistoryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.analysis.get_drawing_analyses(
                drawing_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_drawing_analyses(
            drawing_id, limit=limit, request_options=request_options
        )
        return _response.data

    async def generate_embedding(
        self, drawing_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Generate embedding for a drawing without requiring a trained model.

        This endpoint is used during the training phase to generate embeddings
        for all drawings before training the autoencoder models.

        Parameters
        ----------
        drawing_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.analysis.generate_embedding(
                drawing_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_embedding(drawing_id, request_options=request_options)
        return _response.data

    async def get_analysis_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get dashboard statistics for analyses and drawings.

        This endpoint provides comprehensive statistics for the dashboard
        including drawing counts, analysis results, and model status.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.analysis.get_analysis_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_analysis_stats(request_options=request_options)
        return _response.data

    async def get_analysis_result(
        self, analysis_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AnalysisResultResponse:
        """
        Get analysis results by analysis ID.

        This endpoint retrieves a complete analysis result including
        the drawing information, anomaly analysis, and interpretability
        results if available.

        Parameters
        ----------
        analysis_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisResultResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.analysis.get_analysis_result(
                analysis_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_analysis_result(analysis_id, request_options=request_options)
        return _response.data
