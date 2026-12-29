

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.function_box import FunctionBox
from ..types.function_delta import FunctionDelta
from ..types.function_delta_res0 import FunctionDeltaRes0
from ..types.function_delta_res1 import FunctionDeltaRes1
from ..types.function_delta_type0 import FunctionDeltaType0
from ..types.function_delta_type1 import FunctionDeltaType1
from ..types.function_delta_value_valid import FunctionDeltaValueValid
from ..types.function_line import FunctionLine
from ..types.function_line_avg_valid import FunctionLineAvgValid
from ..types.function_line_max_valid import FunctionLineMaxValid
from ..types.function_line_min_valid import FunctionLineMinValid
from ..types.function_line_temp_valid import FunctionLineTempValid
from ..types.function_polyline import FunctionPolyline
from ..types.function_polyline_avg_valid import FunctionPolylineAvgValid
from ..types.function_polyline_max_valid import FunctionPolylineMaxValid
from ..types.function_polyline_min_valid import FunctionPolylineMinValid
from ..types.function_polyline_temp_valid import FunctionPolylineTempValid
from ..types.function_ref_temp import FunctionRefTemp
from ..types.function_ref_temp_value_valid import FunctionRefTempValueValid
from ..types.function_spot import FunctionSpot
from ..types.function_spot_value_valid import FunctionSpotValueValid
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMeasurementsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_measurements_spots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FunctionSpot]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FunctionSpot]]
            Read all spots
        """
        _response = self._client_wrapper.httpx_client.request(
            "measurements/spots",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionSpot],
                    parse_obj_as(
                        type_=typing.List[FunctionSpot],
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

    def get_measurements_spots_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FunctionSpot]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FunctionSpot]
            Read single spot with given id
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/spots/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionSpot,
                    parse_obj_as(
                        type_=FunctionSpot,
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

    def post_measurements_spots_id(
        self,
        id_: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        x: typing.Optional[int] = OMIT,
        y: typing.Optional[int] = OMIT,
        id: typing.Optional[str] = OMIT,
        value_t: typing.Optional[float] = OMIT,
        value_valid: typing.Optional[FunctionSpotValueValid] = OMIT,
        distance: typing.Optional[float] = OMIT,
        distance_active: typing.Optional[bool] = OMIT,
        emissivity: typing.Optional[float] = OMIT,
        emissivity_active: typing.Optional[bool] = OMIT,
        ambient: typing.Optional[float] = OMIT,
        ambient_active: typing.Optional[bool] = OMIT,
        show_on_trigger: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        x : typing.Optional[int]

        y : typing.Optional[int]

        id : typing.Optional[str]

        value_t : typing.Optional[float]

        value_valid : typing.Optional[FunctionSpotValueValid]

        distance : typing.Optional[float]

        distance_active : typing.Optional[bool]

        emissivity : typing.Optional[float]

        emissivity_active : typing.Optional[bool]

        ambient : typing.Optional[float]

        ambient_active : typing.Optional[bool]

        show_on_trigger : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/spots/{encode_path_param(id_)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "x": x,
                "y": y,
                "id": id,
                "valueT": value_t,
                "valueValid": value_valid,
                "distance": distance,
                "distanceActive": distance_active,
                "emissivity": emissivity,
                "emissivityActive": emissivity_active,
                "ambient": ambient,
                "ambientActive": ambient_active,
                "showOnTrigger": show_on_trigger,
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

    def get_measurements_reftemps(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FunctionRefTemp]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FunctionRefTemp]]
            Read all reference temperature
        """
        _response = self._client_wrapper.httpx_client.request(
            "measurements/reftemps",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionRefTemp],
                    parse_obj_as(
                        type_=typing.List[FunctionRefTemp],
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

    def get_measurements_reftemps_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FunctionRefTemp]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FunctionRefTemp]
            Read single reftemp with given id
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/reftemps/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionRefTemp,
                    parse_obj_as(
                        type_=FunctionRefTemp,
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

    def post_measurements_reftemps_id(
        self,
        id_: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        ref_t: typing.Optional[float] = OMIT,
        value_t: typing.Optional[float] = OMIT,
        value_valid: typing.Optional[FunctionRefTempValueValid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        id : typing.Optional[str]

        ref_t : typing.Optional[float]

        value_t : typing.Optional[float]

        value_valid : typing.Optional[FunctionRefTempValueValid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/reftemps/{encode_path_param(id_)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "id": id,
                "refT": ref_t,
                "valueT": value_t,
                "valueValid": value_valid,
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

    def get_measurements_deltas(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FunctionDelta]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FunctionDelta]]
            Read all delta temperatures
        """
        _response = self._client_wrapper.httpx_client.request(
            "measurements/deltas",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionDelta],
                    parse_obj_as(
                        type_=typing.List[FunctionDelta],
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

    def get_measurements_deltas_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FunctionDelta]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FunctionDelta]
            Read single delta with given id
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/deltas/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionDelta,
                    parse_obj_as(
                        type_=FunctionDelta,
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

    def post_measurements_deltas_id(
        self,
        id_: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        type0: typing.Optional[FunctionDeltaType0] = OMIT,
        id0: typing.Optional[str] = OMIT,
        res0: typing.Optional[FunctionDeltaRes0] = OMIT,
        type1: typing.Optional[FunctionDeltaType1] = OMIT,
        id1: typing.Optional[str] = OMIT,
        res1: typing.Optional[FunctionDeltaRes1] = OMIT,
        value_t: typing.Optional[float] = OMIT,
        value_valid: typing.Optional[FunctionDeltaValueValid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        id : typing.Optional[str]

        type0 : typing.Optional[FunctionDeltaType0]

        id0 : typing.Optional[str]

        res0 : typing.Optional[FunctionDeltaRes0]

        type1 : typing.Optional[FunctionDeltaType1]

        id1 : typing.Optional[str]

        res1 : typing.Optional[FunctionDeltaRes1]

        value_t : typing.Optional[float]

        value_valid : typing.Optional[FunctionDeltaValueValid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/deltas/{encode_path_param(id_)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "id": id,
                "type0": type0,
                "id0": id0,
                "res0": res0,
                "type1": type1,
                "id1": id1,
                "res1": res1,
                "valueT": value_t,
                "valueValid": value_valid,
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

    def get_measurements_boxes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FunctionBox]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FunctionBox]]
            Read all boxes
        """
        _response = self._client_wrapper.httpx_client.request(
            "measurements/boxes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionBox],
                    parse_obj_as(
                        type_=typing.List[FunctionBox],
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

    def get_measurements_boxes_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FunctionBox]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FunctionBox]
            Read single box with given id
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/boxes/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionBox,
                    parse_obj_as(
                        type_=FunctionBox,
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

    def post_measurements_boxes_id(
        self,
        id: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        x: typing.Optional[int] = OMIT,
        y: typing.Optional[int] = OMIT,
        width: typing.Optional[int] = OMIT,
        height: typing.Optional[int] = OMIT,
        calc_max_temp: typing.Optional[bool] = OMIT,
        calc_max_pos: typing.Optional[bool] = OMIT,
        calc_min_temp: typing.Optional[bool] = OMIT,
        calc_min_pos: typing.Optional[bool] = OMIT,
        calc_avg: typing.Optional[bool] = OMIT,
        calc_iso: typing.Optional[bool] = OMIT,
        calc_free_form_mask: typing.Optional[bool] = OMIT,
        free_form_mask: typing.Optional[str] = OMIT,
        max_x: typing.Optional[float] = OMIT,
        max_y: typing.Optional[float] = OMIT,
        max_t: typing.Optional[float] = OMIT,
        max_valid: typing.Optional[float] = OMIT,
        min_x: typing.Optional[float] = OMIT,
        min_y: typing.Optional[float] = OMIT,
        min_t: typing.Optional[float] = OMIT,
        min_valid: typing.Optional[float] = OMIT,
        avg_t: typing.Optional[float] = OMIT,
        avg_valid: typing.Optional[float] = OMIT,
        iso_t: typing.Optional[float] = OMIT,
        iso_valid: typing.Optional[float] = OMIT,
        distance: typing.Optional[float] = OMIT,
        distance_active: typing.Optional[bool] = OMIT,
        emissivity: typing.Optional[float] = OMIT,
        emissivity_active: typing.Optional[bool] = OMIT,
        ambient: typing.Optional[float] = OMIT,
        ambient_active: typing.Optional[bool] = OMIT,
        show_on_trigger: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        x : typing.Optional[int]

        y : typing.Optional[int]

        width : typing.Optional[int]

        height : typing.Optional[int]

        calc_max_temp : typing.Optional[bool]

        calc_max_pos : typing.Optional[bool]

        calc_min_temp : typing.Optional[bool]

        calc_min_pos : typing.Optional[bool]

        calc_avg : typing.Optional[bool]

        calc_iso : typing.Optional[bool]

        calc_free_form_mask : typing.Optional[bool]

        free_form_mask : typing.Optional[str]

        max_x : typing.Optional[float]

        max_y : typing.Optional[float]

        max_t : typing.Optional[float]

        max_valid : typing.Optional[float]

        min_x : typing.Optional[float]

        min_y : typing.Optional[float]

        min_t : typing.Optional[float]

        min_valid : typing.Optional[float]

        avg_t : typing.Optional[float]

        avg_valid : typing.Optional[float]

        iso_t : typing.Optional[float]

        iso_valid : typing.Optional[float]

        distance : typing.Optional[float]

        distance_active : typing.Optional[bool]

        emissivity : typing.Optional[float]

        emissivity_active : typing.Optional[bool]

        ambient : typing.Optional[float]

        ambient_active : typing.Optional[bool]

        show_on_trigger : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/boxes/{encode_path_param(id)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "x": x,
                "y": y,
                "width": width,
                "height": height,
                "calcMaxTemp": calc_max_temp,
                "calcMaxPos": calc_max_pos,
                "calcMinTemp": calc_min_temp,
                "calcMinPos": calc_min_pos,
                "calcAvg": calc_avg,
                "calcIso": calc_iso,
                "calcFreeFormMask": calc_free_form_mask,
                "freeFormMask": free_form_mask,
                "maxX": max_x,
                "maxY": max_y,
                "maxT": max_t,
                "maxValid": max_valid,
                "minX": min_x,
                "minY": min_y,
                "minT": min_t,
                "minValid": min_valid,
                "avgT": avg_t,
                "avgValid": avg_valid,
                "isoT": iso_t,
                "isoValid": iso_valid,
                "distance": distance,
                "distanceActive": distance_active,
                "emissivity": emissivity,
                "emissivityActive": emissivity_active,
                "ambient": ambient,
                "ambientActive": ambient_active,
                "showOnTrigger": show_on_trigger,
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

    def get_measurements_lines(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FunctionLine]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FunctionLine]]
            Read all lines
        """
        _response = self._client_wrapper.httpx_client.request(
            "measurements/lines",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionLine],
                    parse_obj_as(
                        type_=typing.List[FunctionLine],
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

    def get_measurements_lines_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FunctionLine]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FunctionLine]
            Read single line with given id
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/lines/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionLine,
                    parse_obj_as(
                        type_=FunctionLine,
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

    def post_measurements_lines_id(
        self,
        id_: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        x1: typing.Optional[int] = OMIT,
        y1: typing.Optional[int] = OMIT,
        x2: typing.Optional[int] = OMIT,
        y2: typing.Optional[int] = OMIT,
        min_x: typing.Optional[int] = OMIT,
        min_y: typing.Optional[int] = OMIT,
        max_x: typing.Optional[int] = OMIT,
        max_y: typing.Optional[int] = OMIT,
        id: typing.Optional[str] = OMIT,
        avg_t: typing.Optional[float] = OMIT,
        avg_valid: typing.Optional[FunctionLineAvgValid] = OMIT,
        min_t: typing.Optional[float] = OMIT,
        min_valid: typing.Optional[FunctionLineMinValid] = OMIT,
        max_t: typing.Optional[float] = OMIT,
        max_valid: typing.Optional[FunctionLineMaxValid] = OMIT,
        temp_valid: typing.Optional[FunctionLineTempValid] = OMIT,
        temp_array: typing.Optional[typing.Sequence[float]] = OMIT,
        calc_max_temp: typing.Optional[bool] = OMIT,
        calc_max_pos: typing.Optional[bool] = OMIT,
        calc_min_temp: typing.Optional[bool] = OMIT,
        calc_min_pos: typing.Optional[bool] = OMIT,
        calc_avg: typing.Optional[bool] = OMIT,
        calc_cursor: typing.Optional[bool] = OMIT,
        calc_temp_array: typing.Optional[bool] = OMIT,
        distance: typing.Optional[float] = OMIT,
        distance_active: typing.Optional[bool] = OMIT,
        emissivity: typing.Optional[float] = OMIT,
        emissivity_active: typing.Optional[bool] = OMIT,
        ambient: typing.Optional[float] = OMIT,
        ambient_active: typing.Optional[bool] = OMIT,
        show_on_trigger: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        x1 : typing.Optional[int]

        y1 : typing.Optional[int]

        x2 : typing.Optional[int]

        y2 : typing.Optional[int]

        min_x : typing.Optional[int]

        min_y : typing.Optional[int]

        max_x : typing.Optional[int]

        max_y : typing.Optional[int]

        id : typing.Optional[str]

        avg_t : typing.Optional[float]

        avg_valid : typing.Optional[FunctionLineAvgValid]

        min_t : typing.Optional[float]

        min_valid : typing.Optional[FunctionLineMinValid]

        max_t : typing.Optional[float]

        max_valid : typing.Optional[FunctionLineMaxValid]

        temp_valid : typing.Optional[FunctionLineTempValid]

        temp_array : typing.Optional[typing.Sequence[float]]

        calc_max_temp : typing.Optional[bool]

        calc_max_pos : typing.Optional[bool]

        calc_min_temp : typing.Optional[bool]

        calc_min_pos : typing.Optional[bool]

        calc_avg : typing.Optional[bool]

        calc_cursor : typing.Optional[bool]

        calc_temp_array : typing.Optional[bool]

        distance : typing.Optional[float]

        distance_active : typing.Optional[bool]

        emissivity : typing.Optional[float]

        emissivity_active : typing.Optional[bool]

        ambient : typing.Optional[float]

        ambient_active : typing.Optional[bool]

        show_on_trigger : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/lines/{encode_path_param(id_)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2,
                "minX": min_x,
                "minY": min_y,
                "maxX": max_x,
                "maxY": max_y,
                "id": id,
                "avgT": avg_t,
                "avgValid": avg_valid,
                "minT": min_t,
                "minValid": min_valid,
                "maxT": max_t,
                "maxValid": max_valid,
                "tempValid": temp_valid,
                "tempArray": temp_array,
                "calcMaxTemp": calc_max_temp,
                "calcMaxPos": calc_max_pos,
                "calcMinTemp": calc_min_temp,
                "calcMinPos": calc_min_pos,
                "calcAvg": calc_avg,
                "calcCursor": calc_cursor,
                "calcTempArray": calc_temp_array,
                "distance": distance,
                "distanceActive": distance_active,
                "emissivity": emissivity,
                "emissivityActive": emissivity_active,
                "ambient": ambient,
                "ambientActive": ambient_active,
                "showOnTrigger": show_on_trigger,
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

    def get_measurements_polylines(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FunctionPolyline]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FunctionPolyline]]
            Read all polylines
        """
        _response = self._client_wrapper.httpx_client.request(
            "measurements/polylines",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionPolyline],
                    parse_obj_as(
                        type_=typing.List[FunctionPolyline],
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

    def get_measurements_polylines_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FunctionPolyline]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FunctionPolyline]
            Read single polyline with given id
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/polylines/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionPolyline,
                    parse_obj_as(
                        type_=FunctionPolyline,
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

    def post_measurements_polylines_id(
        self,
        id_: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        points: typing.Optional[typing.Sequence[typing.Sequence[int]]] = OMIT,
        min_x: typing.Optional[int] = OMIT,
        min_y: typing.Optional[int] = OMIT,
        max_x: typing.Optional[int] = OMIT,
        max_y: typing.Optional[int] = OMIT,
        id: typing.Optional[str] = OMIT,
        avg_t: typing.Optional[float] = OMIT,
        avg_valid: typing.Optional[FunctionPolylineAvgValid] = OMIT,
        min_t: typing.Optional[float] = OMIT,
        min_valid: typing.Optional[FunctionPolylineMinValid] = OMIT,
        max_t: typing.Optional[float] = OMIT,
        max_valid: typing.Optional[FunctionPolylineMaxValid] = OMIT,
        temp_valid: typing.Optional[FunctionPolylineTempValid] = OMIT,
        temp_array: typing.Optional[typing.Sequence[float]] = OMIT,
        calc_max_temp: typing.Optional[bool] = OMIT,
        calc_max_pos: typing.Optional[bool] = OMIT,
        calc_min_temp: typing.Optional[bool] = OMIT,
        calc_min_pos: typing.Optional[bool] = OMIT,
        calc_avg: typing.Optional[bool] = OMIT,
        calc_cursor: typing.Optional[bool] = OMIT,
        calc_temp_array: typing.Optional[bool] = OMIT,
        distance: typing.Optional[float] = OMIT,
        distance_active: typing.Optional[bool] = OMIT,
        emissivity: typing.Optional[float] = OMIT,
        emissivity_active: typing.Optional[bool] = OMIT,
        ambient: typing.Optional[float] = OMIT,
        ambient_active: typing.Optional[bool] = OMIT,
        show_on_trigger: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        points : typing.Optional[typing.Sequence[typing.Sequence[int]]]

        min_x : typing.Optional[int]

        min_y : typing.Optional[int]

        max_x : typing.Optional[int]

        max_y : typing.Optional[int]

        id : typing.Optional[str]

        avg_t : typing.Optional[float]

        avg_valid : typing.Optional[FunctionPolylineAvgValid]

        min_t : typing.Optional[float]

        min_valid : typing.Optional[FunctionPolylineMinValid]

        max_t : typing.Optional[float]

        max_valid : typing.Optional[FunctionPolylineMaxValid]

        temp_valid : typing.Optional[FunctionPolylineTempValid]

        temp_array : typing.Optional[typing.Sequence[float]]

        calc_max_temp : typing.Optional[bool]

        calc_max_pos : typing.Optional[bool]

        calc_min_temp : typing.Optional[bool]

        calc_min_pos : typing.Optional[bool]

        calc_avg : typing.Optional[bool]

        calc_cursor : typing.Optional[bool]

        calc_temp_array : typing.Optional[bool]

        distance : typing.Optional[float]

        distance_active : typing.Optional[bool]

        emissivity : typing.Optional[float]

        emissivity_active : typing.Optional[bool]

        ambient : typing.Optional[float]

        ambient_active : typing.Optional[bool]

        show_on_trigger : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"measurements/polylines/{encode_path_param(id_)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "points": points,
                "minX": min_x,
                "minY": min_y,
                "maxX": max_x,
                "maxY": max_y,
                "id": id,
                "avgT": avg_t,
                "avgValid": avg_valid,
                "minT": min_t,
                "minValid": min_valid,
                "maxT": max_t,
                "maxValid": max_valid,
                "tempValid": temp_valid,
                "tempArray": temp_array,
                "calcMaxTemp": calc_max_temp,
                "calcMaxPos": calc_max_pos,
                "calcMinTemp": calc_min_temp,
                "calcMinPos": calc_min_pos,
                "calcAvg": calc_avg,
                "calcCursor": calc_cursor,
                "calcTempArray": calc_temp_array,
                "distance": distance,
                "distanceActive": distance_active,
                "emissivity": emissivity,
                "emissivityActive": emissivity_active,
                "ambient": ambient,
                "ambientActive": ambient_active,
                "showOnTrigger": show_on_trigger,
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


class AsyncRawMeasurementsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_measurements_spots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FunctionSpot]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FunctionSpot]]
            Read all spots
        """
        _response = await self._client_wrapper.httpx_client.request(
            "measurements/spots",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionSpot],
                    parse_obj_as(
                        type_=typing.List[FunctionSpot],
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

    async def get_measurements_spots_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FunctionSpot]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FunctionSpot]
            Read single spot with given id
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/spots/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionSpot,
                    parse_obj_as(
                        type_=FunctionSpot,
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

    async def post_measurements_spots_id(
        self,
        id_: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        x: typing.Optional[int] = OMIT,
        y: typing.Optional[int] = OMIT,
        id: typing.Optional[str] = OMIT,
        value_t: typing.Optional[float] = OMIT,
        value_valid: typing.Optional[FunctionSpotValueValid] = OMIT,
        distance: typing.Optional[float] = OMIT,
        distance_active: typing.Optional[bool] = OMIT,
        emissivity: typing.Optional[float] = OMIT,
        emissivity_active: typing.Optional[bool] = OMIT,
        ambient: typing.Optional[float] = OMIT,
        ambient_active: typing.Optional[bool] = OMIT,
        show_on_trigger: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        x : typing.Optional[int]

        y : typing.Optional[int]

        id : typing.Optional[str]

        value_t : typing.Optional[float]

        value_valid : typing.Optional[FunctionSpotValueValid]

        distance : typing.Optional[float]

        distance_active : typing.Optional[bool]

        emissivity : typing.Optional[float]

        emissivity_active : typing.Optional[bool]

        ambient : typing.Optional[float]

        ambient_active : typing.Optional[bool]

        show_on_trigger : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/spots/{encode_path_param(id_)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "x": x,
                "y": y,
                "id": id,
                "valueT": value_t,
                "valueValid": value_valid,
                "distance": distance,
                "distanceActive": distance_active,
                "emissivity": emissivity,
                "emissivityActive": emissivity_active,
                "ambient": ambient,
                "ambientActive": ambient_active,
                "showOnTrigger": show_on_trigger,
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

    async def get_measurements_reftemps(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FunctionRefTemp]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FunctionRefTemp]]
            Read all reference temperature
        """
        _response = await self._client_wrapper.httpx_client.request(
            "measurements/reftemps",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionRefTemp],
                    parse_obj_as(
                        type_=typing.List[FunctionRefTemp],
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

    async def get_measurements_reftemps_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FunctionRefTemp]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FunctionRefTemp]
            Read single reftemp with given id
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/reftemps/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionRefTemp,
                    parse_obj_as(
                        type_=FunctionRefTemp,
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

    async def post_measurements_reftemps_id(
        self,
        id_: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        ref_t: typing.Optional[float] = OMIT,
        value_t: typing.Optional[float] = OMIT,
        value_valid: typing.Optional[FunctionRefTempValueValid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        id : typing.Optional[str]

        ref_t : typing.Optional[float]

        value_t : typing.Optional[float]

        value_valid : typing.Optional[FunctionRefTempValueValid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/reftemps/{encode_path_param(id_)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "id": id,
                "refT": ref_t,
                "valueT": value_t,
                "valueValid": value_valid,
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

    async def get_measurements_deltas(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FunctionDelta]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FunctionDelta]]
            Read all delta temperatures
        """
        _response = await self._client_wrapper.httpx_client.request(
            "measurements/deltas",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionDelta],
                    parse_obj_as(
                        type_=typing.List[FunctionDelta],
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

    async def get_measurements_deltas_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FunctionDelta]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FunctionDelta]
            Read single delta with given id
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/deltas/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionDelta,
                    parse_obj_as(
                        type_=FunctionDelta,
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

    async def post_measurements_deltas_id(
        self,
        id_: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        type0: typing.Optional[FunctionDeltaType0] = OMIT,
        id0: typing.Optional[str] = OMIT,
        res0: typing.Optional[FunctionDeltaRes0] = OMIT,
        type1: typing.Optional[FunctionDeltaType1] = OMIT,
        id1: typing.Optional[str] = OMIT,
        res1: typing.Optional[FunctionDeltaRes1] = OMIT,
        value_t: typing.Optional[float] = OMIT,
        value_valid: typing.Optional[FunctionDeltaValueValid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        id : typing.Optional[str]

        type0 : typing.Optional[FunctionDeltaType0]

        id0 : typing.Optional[str]

        res0 : typing.Optional[FunctionDeltaRes0]

        type1 : typing.Optional[FunctionDeltaType1]

        id1 : typing.Optional[str]

        res1 : typing.Optional[FunctionDeltaRes1]

        value_t : typing.Optional[float]

        value_valid : typing.Optional[FunctionDeltaValueValid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/deltas/{encode_path_param(id_)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "id": id,
                "type0": type0,
                "id0": id0,
                "res0": res0,
                "type1": type1,
                "id1": id1,
                "res1": res1,
                "valueT": value_t,
                "valueValid": value_valid,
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

    async def get_measurements_boxes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FunctionBox]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FunctionBox]]
            Read all boxes
        """
        _response = await self._client_wrapper.httpx_client.request(
            "measurements/boxes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionBox],
                    parse_obj_as(
                        type_=typing.List[FunctionBox],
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

    async def get_measurements_boxes_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FunctionBox]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FunctionBox]
            Read single box with given id
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/boxes/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionBox,
                    parse_obj_as(
                        type_=FunctionBox,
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

    async def post_measurements_boxes_id(
        self,
        id: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        x: typing.Optional[int] = OMIT,
        y: typing.Optional[int] = OMIT,
        width: typing.Optional[int] = OMIT,
        height: typing.Optional[int] = OMIT,
        calc_max_temp: typing.Optional[bool] = OMIT,
        calc_max_pos: typing.Optional[bool] = OMIT,
        calc_min_temp: typing.Optional[bool] = OMIT,
        calc_min_pos: typing.Optional[bool] = OMIT,
        calc_avg: typing.Optional[bool] = OMIT,
        calc_iso: typing.Optional[bool] = OMIT,
        calc_free_form_mask: typing.Optional[bool] = OMIT,
        free_form_mask: typing.Optional[str] = OMIT,
        max_x: typing.Optional[float] = OMIT,
        max_y: typing.Optional[float] = OMIT,
        max_t: typing.Optional[float] = OMIT,
        max_valid: typing.Optional[float] = OMIT,
        min_x: typing.Optional[float] = OMIT,
        min_y: typing.Optional[float] = OMIT,
        min_t: typing.Optional[float] = OMIT,
        min_valid: typing.Optional[float] = OMIT,
        avg_t: typing.Optional[float] = OMIT,
        avg_valid: typing.Optional[float] = OMIT,
        iso_t: typing.Optional[float] = OMIT,
        iso_valid: typing.Optional[float] = OMIT,
        distance: typing.Optional[float] = OMIT,
        distance_active: typing.Optional[bool] = OMIT,
        emissivity: typing.Optional[float] = OMIT,
        emissivity_active: typing.Optional[bool] = OMIT,
        ambient: typing.Optional[float] = OMIT,
        ambient_active: typing.Optional[bool] = OMIT,
        show_on_trigger: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        x : typing.Optional[int]

        y : typing.Optional[int]

        width : typing.Optional[int]

        height : typing.Optional[int]

        calc_max_temp : typing.Optional[bool]

        calc_max_pos : typing.Optional[bool]

        calc_min_temp : typing.Optional[bool]

        calc_min_pos : typing.Optional[bool]

        calc_avg : typing.Optional[bool]

        calc_iso : typing.Optional[bool]

        calc_free_form_mask : typing.Optional[bool]

        free_form_mask : typing.Optional[str]

        max_x : typing.Optional[float]

        max_y : typing.Optional[float]

        max_t : typing.Optional[float]

        max_valid : typing.Optional[float]

        min_x : typing.Optional[float]

        min_y : typing.Optional[float]

        min_t : typing.Optional[float]

        min_valid : typing.Optional[float]

        avg_t : typing.Optional[float]

        avg_valid : typing.Optional[float]

        iso_t : typing.Optional[float]

        iso_valid : typing.Optional[float]

        distance : typing.Optional[float]

        distance_active : typing.Optional[bool]

        emissivity : typing.Optional[float]

        emissivity_active : typing.Optional[bool]

        ambient : typing.Optional[float]

        ambient_active : typing.Optional[bool]

        show_on_trigger : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/boxes/{encode_path_param(id)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "x": x,
                "y": y,
                "width": width,
                "height": height,
                "calcMaxTemp": calc_max_temp,
                "calcMaxPos": calc_max_pos,
                "calcMinTemp": calc_min_temp,
                "calcMinPos": calc_min_pos,
                "calcAvg": calc_avg,
                "calcIso": calc_iso,
                "calcFreeFormMask": calc_free_form_mask,
                "freeFormMask": free_form_mask,
                "maxX": max_x,
                "maxY": max_y,
                "maxT": max_t,
                "maxValid": max_valid,
                "minX": min_x,
                "minY": min_y,
                "minT": min_t,
                "minValid": min_valid,
                "avgT": avg_t,
                "avgValid": avg_valid,
                "isoT": iso_t,
                "isoValid": iso_valid,
                "distance": distance,
                "distanceActive": distance_active,
                "emissivity": emissivity,
                "emissivityActive": emissivity_active,
                "ambient": ambient,
                "ambientActive": ambient_active,
                "showOnTrigger": show_on_trigger,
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

    async def get_measurements_lines(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FunctionLine]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FunctionLine]]
            Read all lines
        """
        _response = await self._client_wrapper.httpx_client.request(
            "measurements/lines",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionLine],
                    parse_obj_as(
                        type_=typing.List[FunctionLine],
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

    async def get_measurements_lines_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FunctionLine]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FunctionLine]
            Read single line with given id
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/lines/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionLine,
                    parse_obj_as(
                        type_=FunctionLine,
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

    async def post_measurements_lines_id(
        self,
        id_: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        x1: typing.Optional[int] = OMIT,
        y1: typing.Optional[int] = OMIT,
        x2: typing.Optional[int] = OMIT,
        y2: typing.Optional[int] = OMIT,
        min_x: typing.Optional[int] = OMIT,
        min_y: typing.Optional[int] = OMIT,
        max_x: typing.Optional[int] = OMIT,
        max_y: typing.Optional[int] = OMIT,
        id: typing.Optional[str] = OMIT,
        avg_t: typing.Optional[float] = OMIT,
        avg_valid: typing.Optional[FunctionLineAvgValid] = OMIT,
        min_t: typing.Optional[float] = OMIT,
        min_valid: typing.Optional[FunctionLineMinValid] = OMIT,
        max_t: typing.Optional[float] = OMIT,
        max_valid: typing.Optional[FunctionLineMaxValid] = OMIT,
        temp_valid: typing.Optional[FunctionLineTempValid] = OMIT,
        temp_array: typing.Optional[typing.Sequence[float]] = OMIT,
        calc_max_temp: typing.Optional[bool] = OMIT,
        calc_max_pos: typing.Optional[bool] = OMIT,
        calc_min_temp: typing.Optional[bool] = OMIT,
        calc_min_pos: typing.Optional[bool] = OMIT,
        calc_avg: typing.Optional[bool] = OMIT,
        calc_cursor: typing.Optional[bool] = OMIT,
        calc_temp_array: typing.Optional[bool] = OMIT,
        distance: typing.Optional[float] = OMIT,
        distance_active: typing.Optional[bool] = OMIT,
        emissivity: typing.Optional[float] = OMIT,
        emissivity_active: typing.Optional[bool] = OMIT,
        ambient: typing.Optional[float] = OMIT,
        ambient_active: typing.Optional[bool] = OMIT,
        show_on_trigger: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        x1 : typing.Optional[int]

        y1 : typing.Optional[int]

        x2 : typing.Optional[int]

        y2 : typing.Optional[int]

        min_x : typing.Optional[int]

        min_y : typing.Optional[int]

        max_x : typing.Optional[int]

        max_y : typing.Optional[int]

        id : typing.Optional[str]

        avg_t : typing.Optional[float]

        avg_valid : typing.Optional[FunctionLineAvgValid]

        min_t : typing.Optional[float]

        min_valid : typing.Optional[FunctionLineMinValid]

        max_t : typing.Optional[float]

        max_valid : typing.Optional[FunctionLineMaxValid]

        temp_valid : typing.Optional[FunctionLineTempValid]

        temp_array : typing.Optional[typing.Sequence[float]]

        calc_max_temp : typing.Optional[bool]

        calc_max_pos : typing.Optional[bool]

        calc_min_temp : typing.Optional[bool]

        calc_min_pos : typing.Optional[bool]

        calc_avg : typing.Optional[bool]

        calc_cursor : typing.Optional[bool]

        calc_temp_array : typing.Optional[bool]

        distance : typing.Optional[float]

        distance_active : typing.Optional[bool]

        emissivity : typing.Optional[float]

        emissivity_active : typing.Optional[bool]

        ambient : typing.Optional[float]

        ambient_active : typing.Optional[bool]

        show_on_trigger : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/lines/{encode_path_param(id_)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2,
                "minX": min_x,
                "minY": min_y,
                "maxX": max_x,
                "maxY": max_y,
                "id": id,
                "avgT": avg_t,
                "avgValid": avg_valid,
                "minT": min_t,
                "minValid": min_valid,
                "maxT": max_t,
                "maxValid": max_valid,
                "tempValid": temp_valid,
                "tempArray": temp_array,
                "calcMaxTemp": calc_max_temp,
                "calcMaxPos": calc_max_pos,
                "calcMinTemp": calc_min_temp,
                "calcMinPos": calc_min_pos,
                "calcAvg": calc_avg,
                "calcCursor": calc_cursor,
                "calcTempArray": calc_temp_array,
                "distance": distance,
                "distanceActive": distance_active,
                "emissivity": emissivity,
                "emissivityActive": emissivity_active,
                "ambient": ambient,
                "ambientActive": ambient_active,
                "showOnTrigger": show_on_trigger,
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

    async def get_measurements_polylines(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FunctionPolyline]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FunctionPolyline]]
            Read all polylines
        """
        _response = await self._client_wrapper.httpx_client.request(
            "measurements/polylines",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FunctionPolyline],
                    parse_obj_as(
                        type_=typing.List[FunctionPolyline],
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

    async def get_measurements_polylines_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FunctionPolyline]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FunctionPolyline]
            Read single polyline with given id
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/polylines/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FunctionPolyline,
                    parse_obj_as(
                        type_=FunctionPolyline,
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

    async def post_measurements_polylines_id(
        self,
        id_: str,
        *,
        active: typing.Optional[bool] = OMIT,
        label: typing.Optional[str] = OMIT,
        points: typing.Optional[typing.Sequence[typing.Sequence[int]]] = OMIT,
        min_x: typing.Optional[int] = OMIT,
        min_y: typing.Optional[int] = OMIT,
        max_x: typing.Optional[int] = OMIT,
        max_y: typing.Optional[int] = OMIT,
        id: typing.Optional[str] = OMIT,
        avg_t: typing.Optional[float] = OMIT,
        avg_valid: typing.Optional[FunctionPolylineAvgValid] = OMIT,
        min_t: typing.Optional[float] = OMIT,
        min_valid: typing.Optional[FunctionPolylineMinValid] = OMIT,
        max_t: typing.Optional[float] = OMIT,
        max_valid: typing.Optional[FunctionPolylineMaxValid] = OMIT,
        temp_valid: typing.Optional[FunctionPolylineTempValid] = OMIT,
        temp_array: typing.Optional[typing.Sequence[float]] = OMIT,
        calc_max_temp: typing.Optional[bool] = OMIT,
        calc_max_pos: typing.Optional[bool] = OMIT,
        calc_min_temp: typing.Optional[bool] = OMIT,
        calc_min_pos: typing.Optional[bool] = OMIT,
        calc_avg: typing.Optional[bool] = OMIT,
        calc_cursor: typing.Optional[bool] = OMIT,
        calc_temp_array: typing.Optional[bool] = OMIT,
        distance: typing.Optional[float] = OMIT,
        distance_active: typing.Optional[bool] = OMIT,
        emissivity: typing.Optional[float] = OMIT,
        emissivity_active: typing.Optional[bool] = OMIT,
        ambient: typing.Optional[float] = OMIT,
        ambient_active: typing.Optional[bool] = OMIT,
        show_on_trigger: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id_ : str

        active : typing.Optional[bool]

        label : typing.Optional[str]

        points : typing.Optional[typing.Sequence[typing.Sequence[int]]]

        min_x : typing.Optional[int]

        min_y : typing.Optional[int]

        max_x : typing.Optional[int]

        max_y : typing.Optional[int]

        id : typing.Optional[str]

        avg_t : typing.Optional[float]

        avg_valid : typing.Optional[FunctionPolylineAvgValid]

        min_t : typing.Optional[float]

        min_valid : typing.Optional[FunctionPolylineMinValid]

        max_t : typing.Optional[float]

        max_valid : typing.Optional[FunctionPolylineMaxValid]

        temp_valid : typing.Optional[FunctionPolylineTempValid]

        temp_array : typing.Optional[typing.Sequence[float]]

        calc_max_temp : typing.Optional[bool]

        calc_max_pos : typing.Optional[bool]

        calc_min_temp : typing.Optional[bool]

        calc_min_pos : typing.Optional[bool]

        calc_avg : typing.Optional[bool]

        calc_cursor : typing.Optional[bool]

        calc_temp_array : typing.Optional[bool]

        distance : typing.Optional[float]

        distance_active : typing.Optional[bool]

        emissivity : typing.Optional[float]

        emissivity_active : typing.Optional[bool]

        ambient : typing.Optional[float]

        ambient_active : typing.Optional[bool]

        show_on_trigger : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"measurements/polylines/{encode_path_param(id_)}",
            method="POST",
            json={
                "active": active,
                "label": label,
                "points": points,
                "minX": min_x,
                "minY": min_y,
                "maxX": max_x,
                "maxY": max_y,
                "id": id,
                "avgT": avg_t,
                "avgValid": avg_valid,
                "minT": min_t,
                "minValid": min_valid,
                "maxT": max_t,
                "maxValid": max_valid,
                "tempValid": temp_valid,
                "tempArray": temp_array,
                "calcMaxTemp": calc_max_temp,
                "calcMaxPos": calc_max_pos,
                "calcMinTemp": calc_min_temp,
                "calcMinPos": calc_min_pos,
                "calcAvg": calc_avg,
                "calcCursor": calc_cursor,
                "calcTempArray": calc_temp_array,
                "distance": distance,
                "distanceActive": distance_active,
                "emissivity": emissivity,
                "emissivityActive": emissivity_active,
                "ambient": ambient,
                "ambientActive": ambient_active,
                "showOnTrigger": show_on_trigger,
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
