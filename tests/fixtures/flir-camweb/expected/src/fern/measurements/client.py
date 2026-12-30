

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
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

    def get_measurements_spots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionSpot]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionSpot]
            Read all spots

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_spots()
        """
        _response = self._raw_client.get_measurements_spots(request_options=request_options)
        return _response.data

    def get_measurements_spots_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionSpot:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionSpot
            Read single spot with given id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_spots_id(
            id="id",
        )
        """
        _response = self._raw_client.get_measurements_spots_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.post_measurements_spots_id(
            id_="id",
        )
        """
        _response = self._raw_client.post_measurements_spots_id(
            id_,
            active=active,
            label=label,
            x=x,
            y=y,
            id=id,
            value_t=value_t,
            value_valid=value_valid,
            distance=distance,
            distance_active=distance_active,
            emissivity=emissivity,
            emissivity_active=emissivity_active,
            ambient=ambient,
            ambient_active=ambient_active,
            show_on_trigger=show_on_trigger,
            request_options=request_options,
        )
        return _response.data

    def get_measurements_reftemps(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionRefTemp]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionRefTemp]
            Read all reference temperature

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_reftemps()
        """
        _response = self._raw_client.get_measurements_reftemps(request_options=request_options)
        return _response.data

    def get_measurements_reftemps_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionRefTemp:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionRefTemp
            Read single reftemp with given id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_reftemps_id(
            id="id",
        )
        """
        _response = self._raw_client.get_measurements_reftemps_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.post_measurements_reftemps_id(
            id_="id",
        )
        """
        _response = self._raw_client.post_measurements_reftemps_id(
            id_,
            active=active,
            label=label,
            id=id,
            ref_t=ref_t,
            value_t=value_t,
            value_valid=value_valid,
            request_options=request_options,
        )
        return _response.data

    def get_measurements_deltas(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionDelta]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionDelta]
            Read all delta temperatures

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_deltas()
        """
        _response = self._raw_client.get_measurements_deltas(request_options=request_options)
        return _response.data

    def get_measurements_deltas_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionDelta:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionDelta
            Read single delta with given id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_deltas_id(
            id="id",
        )
        """
        _response = self._raw_client.get_measurements_deltas_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.post_measurements_deltas_id(
            id_="id",
        )
        """
        _response = self._raw_client.post_measurements_deltas_id(
            id_,
            active=active,
            label=label,
            id=id,
            type0=type0,
            id0=id0,
            res0=res0,
            type1=type1,
            id1=id1,
            res1=res1,
            value_t=value_t,
            value_valid=value_valid,
            request_options=request_options,
        )
        return _response.data

    def get_measurements_boxes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionBox]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionBox]
            Read all boxes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_boxes()
        """
        _response = self._raw_client.get_measurements_boxes(request_options=request_options)
        return _response.data

    def get_measurements_boxes_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionBox:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionBox
            Read single box with given id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_boxes_id(
            id="id",
        )
        """
        _response = self._raw_client.get_measurements_boxes_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.post_measurements_boxes_id(
            id="id",
        )
        """
        _response = self._raw_client.post_measurements_boxes_id(
            id,
            active=active,
            label=label,
            x=x,
            y=y,
            width=width,
            height=height,
            calc_max_temp=calc_max_temp,
            calc_max_pos=calc_max_pos,
            calc_min_temp=calc_min_temp,
            calc_min_pos=calc_min_pos,
            calc_avg=calc_avg,
            calc_iso=calc_iso,
            calc_free_form_mask=calc_free_form_mask,
            free_form_mask=free_form_mask,
            max_x=max_x,
            max_y=max_y,
            max_t=max_t,
            max_valid=max_valid,
            min_x=min_x,
            min_y=min_y,
            min_t=min_t,
            min_valid=min_valid,
            avg_t=avg_t,
            avg_valid=avg_valid,
            iso_t=iso_t,
            iso_valid=iso_valid,
            distance=distance,
            distance_active=distance_active,
            emissivity=emissivity,
            emissivity_active=emissivity_active,
            ambient=ambient,
            ambient_active=ambient_active,
            show_on_trigger=show_on_trigger,
            request_options=request_options,
        )
        return _response.data

    def get_measurements_lines(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionLine]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionLine]
            Read all lines

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_lines()
        """
        _response = self._raw_client.get_measurements_lines(request_options=request_options)
        return _response.data

    def get_measurements_lines_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionLine:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionLine
            Read single line with given id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_lines_id(
            id="id",
        )
        """
        _response = self._raw_client.get_measurements_lines_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.post_measurements_lines_id(
            id_="id",
        )
        """
        _response = self._raw_client.post_measurements_lines_id(
            id_,
            active=active,
            label=label,
            x1=x1,
            y1=y1,
            x2=x2,
            y2=y2,
            min_x=min_x,
            min_y=min_y,
            max_x=max_x,
            max_y=max_y,
            id=id,
            avg_t=avg_t,
            avg_valid=avg_valid,
            min_t=min_t,
            min_valid=min_valid,
            max_t=max_t,
            max_valid=max_valid,
            temp_valid=temp_valid,
            temp_array=temp_array,
            calc_max_temp=calc_max_temp,
            calc_max_pos=calc_max_pos,
            calc_min_temp=calc_min_temp,
            calc_min_pos=calc_min_pos,
            calc_avg=calc_avg,
            calc_cursor=calc_cursor,
            calc_temp_array=calc_temp_array,
            distance=distance,
            distance_active=distance_active,
            emissivity=emissivity,
            emissivity_active=emissivity_active,
            ambient=ambient,
            ambient_active=ambient_active,
            show_on_trigger=show_on_trigger,
            request_options=request_options,
        )
        return _response.data

    def get_measurements_polylines(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionPolyline]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionPolyline]
            Read all polylines

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_polylines()
        """
        _response = self._raw_client.get_measurements_polylines(request_options=request_options)
        return _response.data

    def get_measurements_polylines_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionPolyline:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionPolyline
            Read single polyline with given id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.get_measurements_polylines_id(
            id="id",
        )
        """
        _response = self._raw_client.get_measurements_polylines_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.measurements.post_measurements_polylines_id(
            id_="id",
        )
        """
        _response = self._raw_client.post_measurements_polylines_id(
            id_,
            active=active,
            label=label,
            points=points,
            min_x=min_x,
            min_y=min_y,
            max_x=max_x,
            max_y=max_y,
            id=id,
            avg_t=avg_t,
            avg_valid=avg_valid,
            min_t=min_t,
            min_valid=min_valid,
            max_t=max_t,
            max_valid=max_valid,
            temp_valid=temp_valid,
            temp_array=temp_array,
            calc_max_temp=calc_max_temp,
            calc_max_pos=calc_max_pos,
            calc_min_temp=calc_min_temp,
            calc_min_pos=calc_min_pos,
            calc_avg=calc_avg,
            calc_cursor=calc_cursor,
            calc_temp_array=calc_temp_array,
            distance=distance,
            distance_active=distance_active,
            emissivity=emissivity,
            emissivity_active=emissivity_active,
            ambient=ambient,
            ambient_active=ambient_active,
            show_on_trigger=show_on_trigger,
            request_options=request_options,
        )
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

    async def get_measurements_spots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionSpot]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionSpot]
            Read all spots

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_spots()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_spots(request_options=request_options)
        return _response.data

    async def get_measurements_spots_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionSpot:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionSpot
            Read single spot with given id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_spots_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_spots_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.post_measurements_spots_id(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_measurements_spots_id(
            id_,
            active=active,
            label=label,
            x=x,
            y=y,
            id=id,
            value_t=value_t,
            value_valid=value_valid,
            distance=distance,
            distance_active=distance_active,
            emissivity=emissivity,
            emissivity_active=emissivity_active,
            ambient=ambient,
            ambient_active=ambient_active,
            show_on_trigger=show_on_trigger,
            request_options=request_options,
        )
        return _response.data

    async def get_measurements_reftemps(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionRefTemp]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionRefTemp]
            Read all reference temperature

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_reftemps()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_reftemps(request_options=request_options)
        return _response.data

    async def get_measurements_reftemps_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionRefTemp:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionRefTemp
            Read single reftemp with given id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_reftemps_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_reftemps_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.post_measurements_reftemps_id(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_measurements_reftemps_id(
            id_,
            active=active,
            label=label,
            id=id,
            ref_t=ref_t,
            value_t=value_t,
            value_valid=value_valid,
            request_options=request_options,
        )
        return _response.data

    async def get_measurements_deltas(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionDelta]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionDelta]
            Read all delta temperatures

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_deltas()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_deltas(request_options=request_options)
        return _response.data

    async def get_measurements_deltas_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionDelta:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionDelta
            Read single delta with given id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_deltas_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_deltas_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.post_measurements_deltas_id(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_measurements_deltas_id(
            id_,
            active=active,
            label=label,
            id=id,
            type0=type0,
            id0=id0,
            res0=res0,
            type1=type1,
            id1=id1,
            res1=res1,
            value_t=value_t,
            value_valid=value_valid,
            request_options=request_options,
        )
        return _response.data

    async def get_measurements_boxes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionBox]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionBox]
            Read all boxes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_boxes()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_boxes(request_options=request_options)
        return _response.data

    async def get_measurements_boxes_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionBox:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionBox
            Read single box with given id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_boxes_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_boxes_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.post_measurements_boxes_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_measurements_boxes_id(
            id,
            active=active,
            label=label,
            x=x,
            y=y,
            width=width,
            height=height,
            calc_max_temp=calc_max_temp,
            calc_max_pos=calc_max_pos,
            calc_min_temp=calc_min_temp,
            calc_min_pos=calc_min_pos,
            calc_avg=calc_avg,
            calc_iso=calc_iso,
            calc_free_form_mask=calc_free_form_mask,
            free_form_mask=free_form_mask,
            max_x=max_x,
            max_y=max_y,
            max_t=max_t,
            max_valid=max_valid,
            min_x=min_x,
            min_y=min_y,
            min_t=min_t,
            min_valid=min_valid,
            avg_t=avg_t,
            avg_valid=avg_valid,
            iso_t=iso_t,
            iso_valid=iso_valid,
            distance=distance,
            distance_active=distance_active,
            emissivity=emissivity,
            emissivity_active=emissivity_active,
            ambient=ambient,
            ambient_active=ambient_active,
            show_on_trigger=show_on_trigger,
            request_options=request_options,
        )
        return _response.data

    async def get_measurements_lines(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionLine]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionLine]
            Read all lines

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_lines()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_lines(request_options=request_options)
        return _response.data

    async def get_measurements_lines_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionLine:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionLine
            Read single line with given id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_lines_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_lines_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.post_measurements_lines_id(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_measurements_lines_id(
            id_,
            active=active,
            label=label,
            x1=x1,
            y1=y1,
            x2=x2,
            y2=y2,
            min_x=min_x,
            min_y=min_y,
            max_x=max_x,
            max_y=max_y,
            id=id,
            avg_t=avg_t,
            avg_valid=avg_valid,
            min_t=min_t,
            min_valid=min_valid,
            max_t=max_t,
            max_valid=max_valid,
            temp_valid=temp_valid,
            temp_array=temp_array,
            calc_max_temp=calc_max_temp,
            calc_max_pos=calc_max_pos,
            calc_min_temp=calc_min_temp,
            calc_min_pos=calc_min_pos,
            calc_avg=calc_avg,
            calc_cursor=calc_cursor,
            calc_temp_array=calc_temp_array,
            distance=distance,
            distance_active=distance_active,
            emissivity=emissivity,
            emissivity_active=emissivity_active,
            ambient=ambient,
            ambient_active=ambient_active,
            show_on_trigger=show_on_trigger,
            request_options=request_options,
        )
        return _response.data

    async def get_measurements_polylines(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FunctionPolyline]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionPolyline]
            Read all polylines

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_polylines()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_polylines(request_options=request_options)
        return _response.data

    async def get_measurements_polylines_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionPolyline:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionPolyline
            Read single polyline with given id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.get_measurements_polylines_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_measurements_polylines_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.measurements.post_measurements_polylines_id(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_measurements_polylines_id(
            id_,
            active=active,
            label=label,
            points=points,
            min_x=min_x,
            min_y=min_y,
            max_x=max_x,
            max_y=max_y,
            id=id,
            avg_t=avg_t,
            avg_valid=avg_valid,
            min_t=min_t,
            min_valid=min_valid,
            max_t=max_t,
            max_valid=max_valid,
            temp_valid=temp_valid,
            temp_array=temp_array,
            calc_max_temp=calc_max_temp,
            calc_max_pos=calc_max_pos,
            calc_min_temp=calc_min_temp,
            calc_min_pos=calc_min_pos,
            calc_avg=calc_avg,
            calc_cursor=calc_cursor,
            calc_temp_array=calc_temp_array,
            distance=distance,
            distance_active=distance_active,
            emissivity=emissivity,
            emissivity_active=emissivity_active,
            ambient=ambient,
            ambient_active=ambient_active,
            show_on_trigger=show_on_trigger,
            request_options=request_options,
        )
        return _response.data
