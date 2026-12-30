

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.alarm_actions import AlarmActions
from ..types.digin_alarm import DiginAlarm
from ..types.measure_function_alarm import MeasureFunctionAlarm
from ..types.measure_function_alarm_condition import MeasureFunctionAlarmCondition
from ..types.measure_function_alarm_measure_func_res import MeasureFunctionAlarmMeasureFuncRes
from ..types.measure_function_alarm_measure_func_type import MeasureFunctionAlarmMeasureFuncType
from ..types.temp_sens_alarm import TempSensAlarm
from ..types.temp_sens_alarm_condition import TempSensAlarmCondition
from .raw_client import AsyncRawAlarmsClient, RawAlarmsClient


OMIT = typing.cast(typing.Any, ...)


class AlarmsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAlarmsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAlarmsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAlarmsClient
        """
        return self._raw_client

    def get_alarms_digin(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[DiginAlarm]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DiginAlarm]
            Read all digin alarms

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alarms.get_alarms_digin()
        """
        _response = self._raw_client.get_alarms_digin(request_options=request_options)
        return _response.data

    def get_alarms_digin_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DiginAlarm:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiginAlarm
            Read single digin alarm with given id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alarms.get_alarms_digin_id(
            id="id",
        )
        """
        _response = self._raw_client.get_alarms_digin_id(id, request_options=request_options)
        return _response.data

    def post_alarms_digin_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        triggered: typing.Optional[bool] = OMIT,
        value: typing.Optional[bool] = OMIT,
        actions: typing.Optional[AlarmActions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        active : typing.Optional[bool]

        label : typing.Optional[str]

        triggered : typing.Optional[bool]

        value : typing.Optional[bool]

        actions : typing.Optional[AlarmActions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alarms.post_alarms_digin_id(
            id_="id",
        )
        """
        _response = self._raw_client.post_alarms_digin_id(
            id_,
            id=id,
            active=active,
            label=label,
            triggered=triggered,
            value=value,
            actions=actions,
            request_options=request_options,
        )
        return _response.data

    def get_alarms_measure_function(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MeasureFunctionAlarm]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MeasureFunctionAlarm]
            Read all measure function alarms

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alarms.get_alarms_measure_function()
        """
        _response = self._raw_client.get_alarms_measure_function(request_options=request_options)
        return _response.data

    def get_alarms_measure_function_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MeasureFunctionAlarm:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MeasureFunctionAlarm
            Read single measure function alarm with given id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alarms.get_alarms_measure_function_id(
            id="id",
        )
        """
        _response = self._raw_client.get_alarms_measure_function_id(id, request_options=request_options)
        return _response.data

    def post_alarms_measure_function_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        triggered: typing.Optional[bool] = OMIT,
        duration: typing.Optional[int] = OMIT,
        value: typing.Optional[float] = OMIT,
        condition: typing.Optional[MeasureFunctionAlarmCondition] = OMIT,
        hysteresis: typing.Optional[float] = OMIT,
        measure_func_type: typing.Optional[MeasureFunctionAlarmMeasureFuncType] = OMIT,
        measure_func_id: typing.Optional[str] = OMIT,
        measure_func_res: typing.Optional[MeasureFunctionAlarmMeasureFuncRes] = OMIT,
        actions: typing.Optional[AlarmActions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        active : typing.Optional[bool]

        label : typing.Optional[str]

        triggered : typing.Optional[bool]

        duration : typing.Optional[int]

        value : typing.Optional[float]

        condition : typing.Optional[MeasureFunctionAlarmCondition]

        hysteresis : typing.Optional[float]

        measure_func_type : typing.Optional[MeasureFunctionAlarmMeasureFuncType]

        measure_func_id : typing.Optional[str]

        measure_func_res : typing.Optional[MeasureFunctionAlarmMeasureFuncRes]

        actions : typing.Optional[AlarmActions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alarms.post_alarms_measure_function_id(
            id_="id",
        )
        """
        _response = self._raw_client.post_alarms_measure_function_id(
            id_,
            id=id,
            active=active,
            label=label,
            triggered=triggered,
            duration=duration,
            value=value,
            condition=condition,
            hysteresis=hysteresis,
            measure_func_type=measure_func_type,
            measure_func_id=measure_func_id,
            measure_func_res=measure_func_res,
            actions=actions,
            request_options=request_options,
        )
        return _response.data

    def get_alarms_temperature_sensor(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TempSensAlarm]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TempSensAlarm]
            Read all temperature sensor alarms

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alarms.get_alarms_temperature_sensor()
        """
        _response = self._raw_client.get_alarms_temperature_sensor(request_options=request_options)
        return _response.data

    def get_alarms_temperature_sensor_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TempSensAlarm:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TempSensAlarm
            Read single temperature sensor alarm with given id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alarms.get_alarms_temperature_sensor_id(
            id="id",
        )
        """
        _response = self._raw_client.get_alarms_temperature_sensor_id(id, request_options=request_options)
        return _response.data

    def post_alarms_temperature_sensor_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        triggered: typing.Optional[bool] = OMIT,
        duration: typing.Optional[float] = OMIT,
        value: typing.Optional[float] = OMIT,
        condition: typing.Optional[TempSensAlarmCondition] = OMIT,
        hysteresis: typing.Optional[float] = OMIT,
        actions: typing.Optional[AlarmActions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        active : typing.Optional[str]

        label : typing.Optional[str]

        triggered : typing.Optional[bool]

        duration : typing.Optional[float]

        value : typing.Optional[float]

        condition : typing.Optional[TempSensAlarmCondition]

        hysteresis : typing.Optional[float]

        actions : typing.Optional[AlarmActions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alarms.post_alarms_temperature_sensor_id(
            id_="id",
        )
        """
        _response = self._raw_client.post_alarms_temperature_sensor_id(
            id_,
            id=id,
            active=active,
            label=label,
            triggered=triggered,
            duration=duration,
            value=value,
            condition=condition,
            hysteresis=hysteresis,
            actions=actions,
            request_options=request_options,
        )
        return _response.data


class AsyncAlarmsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAlarmsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAlarmsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAlarmsClient
        """
        return self._raw_client

    async def get_alarms_digin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DiginAlarm]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DiginAlarm]
            Read all digin alarms

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alarms.get_alarms_digin()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alarms_digin(request_options=request_options)
        return _response.data

    async def get_alarms_digin_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DiginAlarm:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiginAlarm
            Read single digin alarm with given id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alarms.get_alarms_digin_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alarms_digin_id(id, request_options=request_options)
        return _response.data

    async def post_alarms_digin_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        triggered: typing.Optional[bool] = OMIT,
        value: typing.Optional[bool] = OMIT,
        actions: typing.Optional[AlarmActions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        active : typing.Optional[bool]

        label : typing.Optional[str]

        triggered : typing.Optional[bool]

        value : typing.Optional[bool]

        actions : typing.Optional[AlarmActions]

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alarms.post_alarms_digin_id(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_alarms_digin_id(
            id_,
            id=id,
            active=active,
            label=label,
            triggered=triggered,
            value=value,
            actions=actions,
            request_options=request_options,
        )
        return _response.data

    async def get_alarms_measure_function(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MeasureFunctionAlarm]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MeasureFunctionAlarm]
            Read all measure function alarms

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alarms.get_alarms_measure_function()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alarms_measure_function(request_options=request_options)
        return _response.data

    async def get_alarms_measure_function_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MeasureFunctionAlarm:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MeasureFunctionAlarm
            Read single measure function alarm with given id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alarms.get_alarms_measure_function_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alarms_measure_function_id(id, request_options=request_options)
        return _response.data

    async def post_alarms_measure_function_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        triggered: typing.Optional[bool] = OMIT,
        duration: typing.Optional[int] = OMIT,
        value: typing.Optional[float] = OMIT,
        condition: typing.Optional[MeasureFunctionAlarmCondition] = OMIT,
        hysteresis: typing.Optional[float] = OMIT,
        measure_func_type: typing.Optional[MeasureFunctionAlarmMeasureFuncType] = OMIT,
        measure_func_id: typing.Optional[str] = OMIT,
        measure_func_res: typing.Optional[MeasureFunctionAlarmMeasureFuncRes] = OMIT,
        actions: typing.Optional[AlarmActions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        active : typing.Optional[bool]

        label : typing.Optional[str]

        triggered : typing.Optional[bool]

        duration : typing.Optional[int]

        value : typing.Optional[float]

        condition : typing.Optional[MeasureFunctionAlarmCondition]

        hysteresis : typing.Optional[float]

        measure_func_type : typing.Optional[MeasureFunctionAlarmMeasureFuncType]

        measure_func_id : typing.Optional[str]

        measure_func_res : typing.Optional[MeasureFunctionAlarmMeasureFuncRes]

        actions : typing.Optional[AlarmActions]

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alarms.post_alarms_measure_function_id(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_alarms_measure_function_id(
            id_,
            id=id,
            active=active,
            label=label,
            triggered=triggered,
            duration=duration,
            value=value,
            condition=condition,
            hysteresis=hysteresis,
            measure_func_type=measure_func_type,
            measure_func_id=measure_func_id,
            measure_func_res=measure_func_res,
            actions=actions,
            request_options=request_options,
        )
        return _response.data

    async def get_alarms_temperature_sensor(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TempSensAlarm]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TempSensAlarm]
            Read all temperature sensor alarms

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alarms.get_alarms_temperature_sensor()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alarms_temperature_sensor(request_options=request_options)
        return _response.data

    async def get_alarms_temperature_sensor_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TempSensAlarm:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TempSensAlarm
            Read single temperature sensor alarm with given id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alarms.get_alarms_temperature_sensor_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alarms_temperature_sensor_id(id, request_options=request_options)
        return _response.data

    async def post_alarms_temperature_sensor_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        triggered: typing.Optional[bool] = OMIT,
        duration: typing.Optional[float] = OMIT,
        value: typing.Optional[float] = OMIT,
        condition: typing.Optional[TempSensAlarmCondition] = OMIT,
        hysteresis: typing.Optional[float] = OMIT,
        actions: typing.Optional[AlarmActions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        active : typing.Optional[str]

        label : typing.Optional[str]

        triggered : typing.Optional[bool]

        duration : typing.Optional[float]

        value : typing.Optional[float]

        condition : typing.Optional[TempSensAlarmCondition]

        hysteresis : typing.Optional[float]

        actions : typing.Optional[AlarmActions]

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alarms.post_alarms_temperature_sensor_id(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_alarms_temperature_sensor_id(
            id_,
            id=id,
            active=active,
            label=label,
            triggered=triggered,
            duration=duration,
            value=value,
            condition=condition,
            hysteresis=hysteresis,
            actions=actions,
            request_options=request_options,
        )
        return _response.data
