

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.alarm_actions import AlarmActions
from ..types.digin_alarm import DiginAlarm
from ..types.measure_function_alarm import MeasureFunctionAlarm
from ..types.measure_function_alarm_condition import MeasureFunctionAlarmCondition
from ..types.measure_function_alarm_measure_func_res import MeasureFunctionAlarmMeasureFuncRes
from ..types.measure_function_alarm_measure_func_type import MeasureFunctionAlarmMeasureFuncType
from ..types.temp_sens_alarm import TempSensAlarm
from ..types.temp_sens_alarm_condition import TempSensAlarmCondition
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAlarmsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_alarms_digin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[DiginAlarm]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[DiginAlarm]]
            Read all digin alarms
        """
        _response = self._client_wrapper.httpx_client.request(
            "alarms/digin",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DiginAlarm],
                    parse_obj_as(
                        type_=typing.List[DiginAlarm],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_alarms_digin_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DiginAlarm]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DiginAlarm]
            Read single digin alarm with given id
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alarms/digin/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiginAlarm,
                    parse_obj_as(
                        type_=DiginAlarm,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alarms/digin/{encode_path_param(id_)}",
            method="POST",
            json={
                "id": id,
                "active": active,
                "label": label,
                "triggered": triggered,
                "value": value,
                "actions": convert_and_respect_annotation_metadata(
                    object_=actions, annotation=AlarmActions, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_alarms_measure_function(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[MeasureFunctionAlarm]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MeasureFunctionAlarm]]
            Read all measure function alarms
        """
        _response = self._client_wrapper.httpx_client.request(
            "alarms/measure-function",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MeasureFunctionAlarm],
                    parse_obj_as(
                        type_=typing.List[MeasureFunctionAlarm],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_alarms_measure_function_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MeasureFunctionAlarm]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MeasureFunctionAlarm]
            Read single measure function alarm with given id
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alarms/measure-function/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MeasureFunctionAlarm,
                    parse_obj_as(
                        type_=MeasureFunctionAlarm,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alarms/measure-function/{encode_path_param(id_)}",
            method="POST",
            json={
                "id": id,
                "active": active,
                "label": label,
                "triggered": triggered,
                "duration": duration,
                "value": value,
                "condition": condition,
                "hysteresis": hysteresis,
                "measureFuncType": measure_func_type,
                "measureFuncId": measure_func_id,
                "measureFuncRes": measure_func_res,
                "actions": convert_and_respect_annotation_metadata(
                    object_=actions, annotation=AlarmActions, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_alarms_temperature_sensor(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[TempSensAlarm]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[TempSensAlarm]]
            Read all temperature sensor alarms
        """
        _response = self._client_wrapper.httpx_client.request(
            "alarms/temperature-sensor",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[TempSensAlarm],
                    parse_obj_as(
                        type_=typing.List[TempSensAlarm],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_alarms_temperature_sensor_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TempSensAlarm]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TempSensAlarm]
            Read single temperature sensor alarm with given id
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alarms/temperature-sensor/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TempSensAlarm,
                    parse_obj_as(
                        type_=TempSensAlarm,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alarms/temperature-sensor/{encode_path_param(id_)}",
            method="POST",
            json={
                "id": id,
                "active": active,
                "label": label,
                "triggered": triggered,
                "duration": duration,
                "value": value,
                "condition": condition,
                "hysteresis": hysteresis,
                "actions": convert_and_respect_annotation_metadata(
                    object_=actions, annotation=AlarmActions, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAlarmsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_alarms_digin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[DiginAlarm]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[DiginAlarm]]
            Read all digin alarms
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alarms/digin",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DiginAlarm],
                    parse_obj_as(
                        type_=typing.List[DiginAlarm],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_alarms_digin_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DiginAlarm]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DiginAlarm]
            Read single digin alarm with given id
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alarms/digin/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiginAlarm,
                    parse_obj_as(
                        type_=DiginAlarm,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alarms/digin/{encode_path_param(id_)}",
            method="POST",
            json={
                "id": id,
                "active": active,
                "label": label,
                "triggered": triggered,
                "value": value,
                "actions": convert_and_respect_annotation_metadata(
                    object_=actions, annotation=AlarmActions, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_alarms_measure_function(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[MeasureFunctionAlarm]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MeasureFunctionAlarm]]
            Read all measure function alarms
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alarms/measure-function",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MeasureFunctionAlarm],
                    parse_obj_as(
                        type_=typing.List[MeasureFunctionAlarm],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_alarms_measure_function_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MeasureFunctionAlarm]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MeasureFunctionAlarm]
            Read single measure function alarm with given id
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alarms/measure-function/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MeasureFunctionAlarm,
                    parse_obj_as(
                        type_=MeasureFunctionAlarm,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alarms/measure-function/{encode_path_param(id_)}",
            method="POST",
            json={
                "id": id,
                "active": active,
                "label": label,
                "triggered": triggered,
                "duration": duration,
                "value": value,
                "condition": condition,
                "hysteresis": hysteresis,
                "measureFuncType": measure_func_type,
                "measureFuncId": measure_func_id,
                "measureFuncRes": measure_func_res,
                "actions": convert_and_respect_annotation_metadata(
                    object_=actions, annotation=AlarmActions, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_alarms_temperature_sensor(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[TempSensAlarm]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[TempSensAlarm]]
            Read all temperature sensor alarms
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alarms/temperature-sensor",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[TempSensAlarm],
                    parse_obj_as(
                        type_=typing.List[TempSensAlarm],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_alarms_temperature_sensor_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TempSensAlarm]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TempSensAlarm]
            Read single temperature sensor alarm with given id
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alarms/temperature-sensor/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TempSensAlarm,
                    parse_obj_as(
                        type_=TempSensAlarm,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alarms/temperature-sensor/{encode_path_param(id_)}",
            method="POST",
            json={
                "id": id,
                "active": active,
                "label": label,
                "triggered": triggered,
                "duration": duration,
                "value": value,
                "condition": condition,
                "hysteresis": hysteresis,
                "actions": convert_and_respect_annotation_metadata(
                    object_=actions, annotation=AlarmActions, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
