

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.calibration_record import CalibrationRecord
from ..types.instrument_record import InstrumentRecord
from ..types.measurement_session import MeasurementSession
from ..types.measurement_session_spec_interval import MeasurementSessionSpecInterval
from ..types.measurement_session_spec_source import MeasurementSessionSpecSource
from ..types.measurement_session_spec_version import MeasurementSessionSpecVersion
from ..types.rf_conditions import RfConditions
from ..types.session_capture import SessionCapture
from .raw_client import AsyncRawMeasurementsClient, RawMeasurementsClient


OMIT = typing.cast(typing.Any, ...)


class MeasurementsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMeasurementsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMeasurementsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMeasurementsClient
        """
        return self._raw_client

    def measurement_sessions_list(
        self, *, run_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MeasurementSession]:
        """
        Parameters
        ----------
        run_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MeasurementSession]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.measurements.measurement_sessions_list()
        """
        _response = self._raw_client.measurement_sessions_list(run_id=run_id, request_options=request_options)
        return _response.data

    def measurement_sessions_create(
        self,
        *,
        captures: typing.Sequence[SessionCapture],
        dut: str,
        profile_id: str,
        title: str,
        calibrations: typing.Optional[typing.Sequence[CalibrationRecord]] = OMIT,
        conditions: typing.Optional[RfConditions] = OMIT,
        instruments: typing.Optional[typing.Sequence[InstrumentRecord]] = OMIT,
        interval: typing.Optional[MeasurementSessionSpecInterval] = OMIT,
        notes: typing.Optional[str] = OMIT,
        operator: typing.Optional[str] = OMIT,
        power_tolerance_db: typing.Optional[float] = OMIT,
        reference_plane: typing.Optional[str] = OMIT,
        source: typing.Optional[MeasurementSessionSpecSource] = OMIT,
        uncertainty_budget: typing.Optional[str] = OMIT,
        version: typing.Optional[MeasurementSessionSpecVersion] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MeasurementSession:
        """
        Parameters
        ----------
        captures : typing.Sequence[SessionCapture]

        dut : str

        profile_id : str

        title : str

        calibrations : typing.Optional[typing.Sequence[CalibrationRecord]]

        conditions : typing.Optional[RfConditions]

        instruments : typing.Optional[typing.Sequence[InstrumentRecord]]

        interval : typing.Optional[MeasurementSessionSpecInterval]

        notes : typing.Optional[str]

        operator : typing.Optional[str]

        power_tolerance_db : typing.Optional[float]

        reference_plane : typing.Optional[str]

        source : typing.Optional[MeasurementSessionSpecSource]

        uncertainty_budget : typing.Optional[str]

        version : typing.Optional[MeasurementSessionSpecVersion]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MeasurementSession
            Successful Response

        Examples
        --------
        import datetime

        from fern import FernApi, SessionCapture, SessionCaptureRole

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.measurements.measurement_sessions_create(
            captures=[
                SessionCapture(
                    acquired_at=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    acquisition_id="acquisition_id",
                    capture_id="capture_id",
                    role=SessionCaptureRole.WITH_DPD,
                    run_id="run_id",
                )
            ],
            dut="dut",
            profile_id="profile_id",
            title="title",
        )
        """
        _response = self._raw_client.measurement_sessions_create(
            captures=captures,
            dut=dut,
            profile_id=profile_id,
            title=title,
            calibrations=calibrations,
            conditions=conditions,
            instruments=instruments,
            interval=interval,
            notes=notes,
            operator=operator,
            power_tolerance_db=power_tolerance_db,
            reference_plane=reference_plane,
            source=source,
            uncertainty_budget=uncertainty_budget,
            version=version,
            request_options=request_options,
        )
        return _response.data

    def measurement_session_get(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MeasurementSession:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MeasurementSession
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.measurements.measurement_session_get(
            session_id="session_id",
        )
        """
        _response = self._raw_client.measurement_session_get(session_id, request_options=request_options)
        return _response.data


class AsyncMeasurementsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMeasurementsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMeasurementsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMeasurementsClient
        """
        return self._raw_client

    async def measurement_sessions_list(
        self, *, run_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MeasurementSession]:
        """
        Parameters
        ----------
        run_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MeasurementSession]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.measurements.measurement_sessions_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.measurement_sessions_list(run_id=run_id, request_options=request_options)
        return _response.data

    async def measurement_sessions_create(
        self,
        *,
        captures: typing.Sequence[SessionCapture],
        dut: str,
        profile_id: str,
        title: str,
        calibrations: typing.Optional[typing.Sequence[CalibrationRecord]] = OMIT,
        conditions: typing.Optional[RfConditions] = OMIT,
        instruments: typing.Optional[typing.Sequence[InstrumentRecord]] = OMIT,
        interval: typing.Optional[MeasurementSessionSpecInterval] = OMIT,
        notes: typing.Optional[str] = OMIT,
        operator: typing.Optional[str] = OMIT,
        power_tolerance_db: typing.Optional[float] = OMIT,
        reference_plane: typing.Optional[str] = OMIT,
        source: typing.Optional[MeasurementSessionSpecSource] = OMIT,
        uncertainty_budget: typing.Optional[str] = OMIT,
        version: typing.Optional[MeasurementSessionSpecVersion] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MeasurementSession:
        """
        Parameters
        ----------
        captures : typing.Sequence[SessionCapture]

        dut : str

        profile_id : str

        title : str

        calibrations : typing.Optional[typing.Sequence[CalibrationRecord]]

        conditions : typing.Optional[RfConditions]

        instruments : typing.Optional[typing.Sequence[InstrumentRecord]]

        interval : typing.Optional[MeasurementSessionSpecInterval]

        notes : typing.Optional[str]

        operator : typing.Optional[str]

        power_tolerance_db : typing.Optional[float]

        reference_plane : typing.Optional[str]

        source : typing.Optional[MeasurementSessionSpecSource]

        uncertainty_budget : typing.Optional[str]

        version : typing.Optional[MeasurementSessionSpecVersion]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MeasurementSession
            Successful Response

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, SessionCapture, SessionCaptureRole

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.measurements.measurement_sessions_create(
                captures=[
                    SessionCapture(
                        acquired_at=datetime.datetime.fromisoformat(
                            "2024-01-15 09:30:00+00:00",
                        ),
                        acquisition_id="acquisition_id",
                        capture_id="capture_id",
                        role=SessionCaptureRole.WITH_DPD,
                        run_id="run_id",
                    )
                ],
                dut="dut",
                profile_id="profile_id",
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.measurement_sessions_create(
            captures=captures,
            dut=dut,
            profile_id=profile_id,
            title=title,
            calibrations=calibrations,
            conditions=conditions,
            instruments=instruments,
            interval=interval,
            notes=notes,
            operator=operator,
            power_tolerance_db=power_tolerance_db,
            reference_plane=reference_plane,
            source=source,
            uncertainty_budget=uncertainty_budget,
            version=version,
            request_options=request_options,
        )
        return _response.data

    async def measurement_session_get(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MeasurementSession:
        """
        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MeasurementSession
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.measurements.measurement_session_get(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.measurement_session_get(session_id, request_options=request_options)
        return _response.data
