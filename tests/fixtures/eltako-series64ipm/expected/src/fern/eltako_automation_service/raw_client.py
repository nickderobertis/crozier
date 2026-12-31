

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
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.automation_response import AutomationResponse
from ..types.configuration import Configuration
from ..types.response_item import ResponseItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEltakoAutomationServiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def services_automations_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AutomationResponse]]:
        """
        Get a list with all automations.

        ELTAKO Basic Automations are used to add functionality to the devices managed by the SERIES 62-IP(M)- & 64-IPM devices.
        Events of a sensor device such as a press of a button or the modification of a characteristic (e.g. motion detected) can trigger an automation resulting in an action for an actuator device.

        The request will return an array of automations.
        Since ESR62- & ESR64 device automations and ESB62- & ESB64 device automations differ from EUD62- & EUD64 device automations, the automations details below are listed separate.

        ## ESR62IP-, ESR64IPM- & ESB62IP & ESB64-IPM Automations
        ### Logic
        The logic of an automation is a human-readable designator for a behavior between an input device and an output device.
        For this purpose different logics have been introduced.
        - **impulse switch**: On an impulse (f.e. the press of a button) of the input device, an action directed at the output device is triggered.
        - **switch**: On an impulse or the release (f.e. the press or release of a button) of the input device, an action directed at the output device is triggered.
        - **normally opened**: This logic assumes the output actuator is normally opened (inactive).
          The impulse of the input device leads to closing the output of the actuator, while the release of the input device leads to the reopening of the output of the actuator.
        - **normally closed**: This logic assumes the output actuator is normally closed (active).
          The impulse of the input device leads to opening the output of the actuator, while the release of the input device leads to the reclosing of the output of the actuator.
        - **target**: On an impulse (f.e. the press of a button) of the input device, the output device is requested to assume the target value of the automations addOn.
          If the target value is omitted from the automation, the target toggles between the maximum and minimum value after each impulse of the input device.

        Please refer to the Workflows section for detailed use cases for the different SERIES 64-IPM device as not all device support all logics and some logics require different addOns for different devices.

        ### AddOns
        AddOns provide additional information to extend the behavior of automations by different parameters.
        These could instantiate timers, perform some exemptions or simply provide additional data.
        For this purpose, the following addOns have been introduced:

        | Addon | Supported Devices | Description |
        | --- | --- | --- |
        | `targetValue` | ESB62NP-IP, ESB64NP-IPM, ESR62-IP, ESR64-IPM | The targetValue addOn is used with target logic to provide a desired target value for automation. |
        | `offTimer` | ESR62-IP, ESR64-IPM | A short button press turns off the device after the given time |
        | `longPressOffTimer` | ESR62-IP, ESR64-IPM | A long button press turns off the device after the given time |
        | `prewarning` | ESR62-IP, ESR64-IPM | Let the relay flicker 3 times at increasingly shorter intervals 30 seconds before turning off, this addon is to be combined with the offtimer addon or the longPressOffTimer addon |
        | `shortPressNormallyOpened` | ESB62NP-IP, ESB64NP-IPM | The shortPressNormallyOpened addOn is used with targetValue addOn to control the ESB in GS4 mode |
        | `extraLongPressNormallyOpened` | ESB64NP-IPM | The extraLongPressNormallyOpened addOn is used to tell the ESB if the last tilt angle shall be stored as new automaticSlat angle |
        | `automaticReversal` | ESB64NP-IPM | The automaticReversal addOn is used in ESB to tilt the blind back to this angle, when the lower end position is reached |
        | `automaticSlat` | ESB64NP-IPM | The automaticSlat addOn is used in ESB to tilt the blind back to this angle, when the motion of the blind is stopped |
        | `sceneButton` | ESB64NP-IPM | The sceneButton addOn is used in ESB to indicate, that this button is a scene button. This is necessary, because the scene button has a slightly different behaviour as the other buttons |
        | `sceneValueOverride` | ESB64NP-IPM | The sceneValueOverride addOn is used in ESB to override the configured target value, when the button is pressed for at least 3 sec and maximum of 10 sec |
        | `sceneWithReferenceMovement` | ESB64NP-IPM | The sceneWithReferenceMovement addOn is used in ESB to indicate, if the shader shall move to the upper end position before the shader is moved to the targetValue |
        | `targetAngle` | ESB64NP-IPM | The targetAngle addOn is used in ESB to tilt the shader to the configured angle, when the shader has reached the targetValue |

        Not all devices support automations with all AddOns.

        ## EUD62IP(M)- & EUD64-IPM Automations
        ### EUD Automation Logic
        The logic for EUD62IP(M)- & EUD64-IPM automations is slightly different from the device automations above.
        The automation core builds the automation logic.
        Each automation logic supports different logicConfigurations to unify the behavior of the device.
        Some logics support additional extensions to the logic itself, which also can be configured in the logicConfiguration.
        Overview of the different logics and their possible configurations below.

        | Logic | Description | Required LogicConfiguration | [Supported Extensions](#logicconfiguration-extensions) |
        | --- | --- | --- | --- |
        | [`universalButtonDimmer`](#universalbuttondimmer) | The universalButtonDimmer logic is the default automation logic and used to control the EUD device with a single button. | `turnOnDuration`, `turnOffDuration`, `dimDuration` | `childrenRoomExtension`, `slumberExtension` |
        | [`directionalUpButtonDimmer`](#directionalupbuttondimmer) | The directionalUpButtonDimmer logic is used to turn on and dim up the EUD device. | `turnOnDuration`, `dimDuration` | `childrenRoomExtension`, `lightAlarmExtension` |
        | [`directionalDownButtonDimmer`](#directionaldownbuttondimmer) | The directionalDownButtonDimmer logic is used to turn off and dim down the EUD device. | `turnOffDuration`, `dimDuration` | `slumberExtension` |
        | [`centralUpButtonDimmer`](#centralupbuttondimmer) | The centralUpButtonDimmer logic is used to turn on the EUD device to `maximumBrightness`. | `turnOnDuration` | |
        | [`centralDownButtonDimmer`](#centraldownbuttondimmer) | The centralDownButtonDimmer logic is used to turn off the EUD device. | `turnOffDuration` | |
        | [`sceneButtonDimmer`](#scenebuttondimmer) | The sceneButtonDimmer logic is used to link the currentBrightness to a scene and dim to the scene. | `turnOnDuration`, `turnOffDuration`, `dimDuration`, `targetBrightness` | `sceneValueOverrideExtension` |

        ### Button Press Behavior
        #### universalButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is off, it is switched on to `lastBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`
          - If the device is on, the device is switched off with the provided `turnOffDuration`, without updating `lastBrightness`
        - **Long Press**
          - If the device is off and the childrenRoomExtension is enabled, the device dims to the `childrenRoomExtension.targetBrightness` with the provided `childrenRoomExtension.dimDuration`, without updating `lastBrightness`
          - If the device is off and the childrenRoomExtension is disabled, the device dims to the `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
          - If the device is on, the device dims up to the `minimumBrightness` or `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
        - **Double Click**
          - If the device is on and the slumberExtension is enabled, the device dims towards 0% with the provided `slumberExtension.dimDuration`, without updating `lastBrightness`

        #### directionalUpButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is off, it is switched on to `lastBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`
        - **Long Press**
          - If the device is off and the childrenRoomExtension is enabled, the device dims to the `childrenRoomExtension.targetBrightness` with the provided `childrenRoomExtension.dimDuration`, without updating `lastBrightness`
          - If the device is off and the childrenRoomExtension is disabled, the device dims to the `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
          - If the device is on, the device dims up to the `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
        - **Double Click**
          - If the device is off and the lightAlarmExtension is enabled, the device dims to the `maximumBrightness` with the provided `lightAlarmExtension.dimDuration`, without updating `lastBrightness`

        #### directionalDownButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is on, the device is switched off with the provided `turnOffDuration`, without updating `lastBrightness`
        - **Long Press**
          - If the device is on, the device dims down to the `minimumBrightness` with the provided `dimDuration` and updates `lastBrightness`
        - **Double Click**
          - If the device is on and the slumberExtension is enabled, the device dims towards 0% with the provided `slumberExtension.dimDuration`, without updating `lastBrightness`

        #### centralUpButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is off, it is switched on to `maximumBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`
          - If the device is on, it dims to `maximumBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`

        #### centralDownButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is on, it is switched off with the provided `turnOffDuration`, without updating `lastBrightness`

        #### sceneButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is off, it is switched on to `sceneValue` with the provided `turnOnDuration`, without updating `lastBrightness`
          - If the device is on, it dims to the provided `sceneValue`, with the provided `dimDuration`, without updating `lastBrightness`
        - **Long Press**
          - If the device is pressed for 3 seconds or more, but less than 10 seconds and the `sceneValueOverrideExtension` is enabled, the `sceneValue` is updated with the `currentBrightness` of the device

        ### LogicConfiguration Extensions
        | Extension | Description | Configuration Parameter | Supported Logics |
        | --- | --- | --- | --- |
        | `childrenRoomExtension` | The childrenRoomExtension is used to dim the EUD device to a specific value. This can be set to a low `targetBrightness` and a low `dimDuration` in order to not wake up sleeping children. | `enabled`, `dimDuration`, `targetBrightness` | [`universalButtonDimmer`](#universalbuttondimmer), [`directionalUpButtonDimmer`](#directionalupbuttondimmer) |
        | `slumberExtension` | The slumberExtension is used to gradually dim the EUD device to zero brightness. This can be set with a low `dimDuration` to create a soothing fade-out effect, helping to promote relaxation or sleep. | `enabled`, `dimDuration` | [`universalButtonDimmer`](#universalbuttondimmer), [`directionalDownButtonDimmer`](#directionaldownbuttondimmer) |
        | `lightAlarmExtension` | The lightAlarmExtension is used to gradually increase the brightness of the EUD device to the `maximumBrightness`. This can be set with a longer dimDuration to simulate a sunrise effect, helping to gently wake up the user. | `enabled`, `dimDuration` | [`directionalUpButtonDimmer`](#directionalupbuttondimmer) |
        | `sceneValueOverrideExtension` | The sceneValueOverrideExtension is used to override the `sceneValue` of the sceneButtonDimmer logic with the `currentBrightness` onto the scene. | `enabled` | [`sceneButtonDimmer`](#scenebuttondimmer) |

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AutomationResponse]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/eltako/automations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AutomationResponse],
                    parse_obj_as(
                        type_=typing.List[AutomationResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def services_automations_post(
        self,
        *,
        configuration: typing.Optional[Configuration] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AutomationResponse]:
        """
        Creates a new entity of an ELTAKO Basic Automation as specified within the body of the request.

        The `automationGuid` is automatically generated by the device.

        Parameters
        ----------
        configuration : typing.Optional[Configuration]

        description : typing.Optional[str]
            Human-readable explanation of automation.

        enabled : typing.Optional[bool]
            Flag that indicates whether the rule should be evaluated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AutomationResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/eltako/automations",
            method="POST",
            json={
                "configuration": convert_and_respect_annotation_metadata(
                    object_=configuration, annotation=Configuration, direction="write"
                ),
                "description": description,
                "enabled": enabled,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AutomationResponse,
                    parse_obj_as(
                        type_=AutomationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def services_automations_delete(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResponseItem]:
        """
        Performs a soft reset of the eltako basic automaions.

        All automations are removed, the default factory settings automation is recreated with a new `automationGuid`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "services/eltako/automations",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def services_automations_id_get(
        self, automation_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AutomationResponse]:
        """
        Get a specific automation.

        For a detailed specification of the automation structured, please refer to the `services/eltako/automations:GET` endpoint.

        Parameters
        ----------
        automation_guid : str
            A globally unique identifier for an automation configuration within the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AutomationResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/eltako/automations/{encode_path_param(automation_guid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AutomationResponse,
                    parse_obj_as(
                        type_=AutomationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def services_automations_id_put(
        self,
        automation_guid: str,
        *,
        configuration: typing.Optional[Configuration] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AutomationResponse]:
        """
        Update an automation.

        For a detailed specification of the automation structured, please refer to the `services/eltako/automations:GET` endpoint.

        #### Hint:

        Some of the examples for the ELTAKO device ESB62-IP and ESB64-IPM are using an `inputChannel1`, the same applies to `inputChannel2` and `inputBridged`.

        Parameters
        ----------
        automation_guid : str
            A globally unique identifier for an automation configuration within the SERIES 64-IPM device.

        configuration : typing.Optional[Configuration]

        description : typing.Optional[str]
            Human-readable explanation of automation.

        enabled : typing.Optional[bool]
            Flag that indicates whether the rule should be evaluated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AutomationResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/eltako/automations/{encode_path_param(automation_guid)}",
            method="PUT",
            json={
                "configuration": convert_and_respect_annotation_metadata(
                    object_=configuration, annotation=Configuration, direction="write"
                ),
                "description": description,
                "enabled": enabled,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AutomationResponse,
                    parse_obj_as(
                        type_=AutomationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def services_automations_id_delete(
        self, automation_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResponseItem]:
        """
        Deletes a specific automation by the specified automationGuid provided through the uri of the request.

        For a detailed specification of the automation structured, please refer to the `services/eltako/automations:GET` endpoint.

        Parameters
        ----------
        automation_guid : str
            A globally unique identifier for an automation configuration within the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Generic Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"services/eltako/automations/{encode_path_param(automation_guid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawEltakoAutomationServiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def services_automations_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AutomationResponse]]:
        """
        Get a list with all automations.

        ELTAKO Basic Automations are used to add functionality to the devices managed by the SERIES 62-IP(M)- & 64-IPM devices.
        Events of a sensor device such as a press of a button or the modification of a characteristic (e.g. motion detected) can trigger an automation resulting in an action for an actuator device.

        The request will return an array of automations.
        Since ESR62- & ESR64 device automations and ESB62- & ESB64 device automations differ from EUD62- & EUD64 device automations, the automations details below are listed separate.

        ## ESR62IP-, ESR64IPM- & ESB62IP & ESB64-IPM Automations
        ### Logic
        The logic of an automation is a human-readable designator for a behavior between an input device and an output device.
        For this purpose different logics have been introduced.
        - **impulse switch**: On an impulse (f.e. the press of a button) of the input device, an action directed at the output device is triggered.
        - **switch**: On an impulse or the release (f.e. the press or release of a button) of the input device, an action directed at the output device is triggered.
        - **normally opened**: This logic assumes the output actuator is normally opened (inactive).
          The impulse of the input device leads to closing the output of the actuator, while the release of the input device leads to the reopening of the output of the actuator.
        - **normally closed**: This logic assumes the output actuator is normally closed (active).
          The impulse of the input device leads to opening the output of the actuator, while the release of the input device leads to the reclosing of the output of the actuator.
        - **target**: On an impulse (f.e. the press of a button) of the input device, the output device is requested to assume the target value of the automations addOn.
          If the target value is omitted from the automation, the target toggles between the maximum and minimum value after each impulse of the input device.

        Please refer to the Workflows section for detailed use cases for the different SERIES 64-IPM device as not all device support all logics and some logics require different addOns for different devices.

        ### AddOns
        AddOns provide additional information to extend the behavior of automations by different parameters.
        These could instantiate timers, perform some exemptions or simply provide additional data.
        For this purpose, the following addOns have been introduced:

        | Addon | Supported Devices | Description |
        | --- | --- | --- |
        | `targetValue` | ESB62NP-IP, ESB64NP-IPM, ESR62-IP, ESR64-IPM | The targetValue addOn is used with target logic to provide a desired target value for automation. |
        | `offTimer` | ESR62-IP, ESR64-IPM | A short button press turns off the device after the given time |
        | `longPressOffTimer` | ESR62-IP, ESR64-IPM | A long button press turns off the device after the given time |
        | `prewarning` | ESR62-IP, ESR64-IPM | Let the relay flicker 3 times at increasingly shorter intervals 30 seconds before turning off, this addon is to be combined with the offtimer addon or the longPressOffTimer addon |
        | `shortPressNormallyOpened` | ESB62NP-IP, ESB64NP-IPM | The shortPressNormallyOpened addOn is used with targetValue addOn to control the ESB in GS4 mode |
        | `extraLongPressNormallyOpened` | ESB64NP-IPM | The extraLongPressNormallyOpened addOn is used to tell the ESB if the last tilt angle shall be stored as new automaticSlat angle |
        | `automaticReversal` | ESB64NP-IPM | The automaticReversal addOn is used in ESB to tilt the blind back to this angle, when the lower end position is reached |
        | `automaticSlat` | ESB64NP-IPM | The automaticSlat addOn is used in ESB to tilt the blind back to this angle, when the motion of the blind is stopped |
        | `sceneButton` | ESB64NP-IPM | The sceneButton addOn is used in ESB to indicate, that this button is a scene button. This is necessary, because the scene button has a slightly different behaviour as the other buttons |
        | `sceneValueOverride` | ESB64NP-IPM | The sceneValueOverride addOn is used in ESB to override the configured target value, when the button is pressed for at least 3 sec and maximum of 10 sec |
        | `sceneWithReferenceMovement` | ESB64NP-IPM | The sceneWithReferenceMovement addOn is used in ESB to indicate, if the shader shall move to the upper end position before the shader is moved to the targetValue |
        | `targetAngle` | ESB64NP-IPM | The targetAngle addOn is used in ESB to tilt the shader to the configured angle, when the shader has reached the targetValue |

        Not all devices support automations with all AddOns.

        ## EUD62IP(M)- & EUD64-IPM Automations
        ### EUD Automation Logic
        The logic for EUD62IP(M)- & EUD64-IPM automations is slightly different from the device automations above.
        The automation core builds the automation logic.
        Each automation logic supports different logicConfigurations to unify the behavior of the device.
        Some logics support additional extensions to the logic itself, which also can be configured in the logicConfiguration.
        Overview of the different logics and their possible configurations below.

        | Logic | Description | Required LogicConfiguration | [Supported Extensions](#logicconfiguration-extensions) |
        | --- | --- | --- | --- |
        | [`universalButtonDimmer`](#universalbuttondimmer) | The universalButtonDimmer logic is the default automation logic and used to control the EUD device with a single button. | `turnOnDuration`, `turnOffDuration`, `dimDuration` | `childrenRoomExtension`, `slumberExtension` |
        | [`directionalUpButtonDimmer`](#directionalupbuttondimmer) | The directionalUpButtonDimmer logic is used to turn on and dim up the EUD device. | `turnOnDuration`, `dimDuration` | `childrenRoomExtension`, `lightAlarmExtension` |
        | [`directionalDownButtonDimmer`](#directionaldownbuttondimmer) | The directionalDownButtonDimmer logic is used to turn off and dim down the EUD device. | `turnOffDuration`, `dimDuration` | `slumberExtension` |
        | [`centralUpButtonDimmer`](#centralupbuttondimmer) | The centralUpButtonDimmer logic is used to turn on the EUD device to `maximumBrightness`. | `turnOnDuration` | |
        | [`centralDownButtonDimmer`](#centraldownbuttondimmer) | The centralDownButtonDimmer logic is used to turn off the EUD device. | `turnOffDuration` | |
        | [`sceneButtonDimmer`](#scenebuttondimmer) | The sceneButtonDimmer logic is used to link the currentBrightness to a scene and dim to the scene. | `turnOnDuration`, `turnOffDuration`, `dimDuration`, `targetBrightness` | `sceneValueOverrideExtension` |

        ### Button Press Behavior
        #### universalButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is off, it is switched on to `lastBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`
          - If the device is on, the device is switched off with the provided `turnOffDuration`, without updating `lastBrightness`
        - **Long Press**
          - If the device is off and the childrenRoomExtension is enabled, the device dims to the `childrenRoomExtension.targetBrightness` with the provided `childrenRoomExtension.dimDuration`, without updating `lastBrightness`
          - If the device is off and the childrenRoomExtension is disabled, the device dims to the `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
          - If the device is on, the device dims up to the `minimumBrightness` or `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
        - **Double Click**
          - If the device is on and the slumberExtension is enabled, the device dims towards 0% with the provided `slumberExtension.dimDuration`, without updating `lastBrightness`

        #### directionalUpButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is off, it is switched on to `lastBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`
        - **Long Press**
          - If the device is off and the childrenRoomExtension is enabled, the device dims to the `childrenRoomExtension.targetBrightness` with the provided `childrenRoomExtension.dimDuration`, without updating `lastBrightness`
          - If the device is off and the childrenRoomExtension is disabled, the device dims to the `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
          - If the device is on, the device dims up to the `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
        - **Double Click**
          - If the device is off and the lightAlarmExtension is enabled, the device dims to the `maximumBrightness` with the provided `lightAlarmExtension.dimDuration`, without updating `lastBrightness`

        #### directionalDownButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is on, the device is switched off with the provided `turnOffDuration`, without updating `lastBrightness`
        - **Long Press**
          - If the device is on, the device dims down to the `minimumBrightness` with the provided `dimDuration` and updates `lastBrightness`
        - **Double Click**
          - If the device is on and the slumberExtension is enabled, the device dims towards 0% with the provided `slumberExtension.dimDuration`, without updating `lastBrightness`

        #### centralUpButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is off, it is switched on to `maximumBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`
          - If the device is on, it dims to `maximumBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`

        #### centralDownButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is on, it is switched off with the provided `turnOffDuration`, without updating `lastBrightness`

        #### sceneButtonDimmer
        [↑ top ↑](#eud-automation-logic)
        - **Short Press**
          - If the device is off, it is switched on to `sceneValue` with the provided `turnOnDuration`, without updating `lastBrightness`
          - If the device is on, it dims to the provided `sceneValue`, with the provided `dimDuration`, without updating `lastBrightness`
        - **Long Press**
          - If the device is pressed for 3 seconds or more, but less than 10 seconds and the `sceneValueOverrideExtension` is enabled, the `sceneValue` is updated with the `currentBrightness` of the device

        ### LogicConfiguration Extensions
        | Extension | Description | Configuration Parameter | Supported Logics |
        | --- | --- | --- | --- |
        | `childrenRoomExtension` | The childrenRoomExtension is used to dim the EUD device to a specific value. This can be set to a low `targetBrightness` and a low `dimDuration` in order to not wake up sleeping children. | `enabled`, `dimDuration`, `targetBrightness` | [`universalButtonDimmer`](#universalbuttondimmer), [`directionalUpButtonDimmer`](#directionalupbuttondimmer) |
        | `slumberExtension` | The slumberExtension is used to gradually dim the EUD device to zero brightness. This can be set with a low `dimDuration` to create a soothing fade-out effect, helping to promote relaxation or sleep. | `enabled`, `dimDuration` | [`universalButtonDimmer`](#universalbuttondimmer), [`directionalDownButtonDimmer`](#directionaldownbuttondimmer) |
        | `lightAlarmExtension` | The lightAlarmExtension is used to gradually increase the brightness of the EUD device to the `maximumBrightness`. This can be set with a longer dimDuration to simulate a sunrise effect, helping to gently wake up the user. | `enabled`, `dimDuration` | [`directionalUpButtonDimmer`](#directionalupbuttondimmer) |
        | `sceneValueOverrideExtension` | The sceneValueOverrideExtension is used to override the `sceneValue` of the sceneButtonDimmer logic with the `currentBrightness` onto the scene. | `enabled` | [`sceneButtonDimmer`](#scenebuttondimmer) |

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AutomationResponse]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/eltako/automations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AutomationResponse],
                    parse_obj_as(
                        type_=typing.List[AutomationResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def services_automations_post(
        self,
        *,
        configuration: typing.Optional[Configuration] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AutomationResponse]:
        """
        Creates a new entity of an ELTAKO Basic Automation as specified within the body of the request.

        The `automationGuid` is automatically generated by the device.

        Parameters
        ----------
        configuration : typing.Optional[Configuration]

        description : typing.Optional[str]
            Human-readable explanation of automation.

        enabled : typing.Optional[bool]
            Flag that indicates whether the rule should be evaluated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AutomationResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/eltako/automations",
            method="POST",
            json={
                "configuration": convert_and_respect_annotation_metadata(
                    object_=configuration, annotation=Configuration, direction="write"
                ),
                "description": description,
                "enabled": enabled,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AutomationResponse,
                    parse_obj_as(
                        type_=AutomationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def services_automations_delete(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Performs a soft reset of the eltako basic automaions.

        All automations are removed, the default factory settings automation is recreated with a new `automationGuid`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "services/eltako/automations",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def services_automations_id_get(
        self, automation_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AutomationResponse]:
        """
        Get a specific automation.

        For a detailed specification of the automation structured, please refer to the `services/eltako/automations:GET` endpoint.

        Parameters
        ----------
        automation_guid : str
            A globally unique identifier for an automation configuration within the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AutomationResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/eltako/automations/{encode_path_param(automation_guid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AutomationResponse,
                    parse_obj_as(
                        type_=AutomationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def services_automations_id_put(
        self,
        automation_guid: str,
        *,
        configuration: typing.Optional[Configuration] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AutomationResponse]:
        """
        Update an automation.

        For a detailed specification of the automation structured, please refer to the `services/eltako/automations:GET` endpoint.

        #### Hint:

        Some of the examples for the ELTAKO device ESB62-IP and ESB64-IPM are using an `inputChannel1`, the same applies to `inputChannel2` and `inputBridged`.

        Parameters
        ----------
        automation_guid : str
            A globally unique identifier for an automation configuration within the SERIES 64-IPM device.

        configuration : typing.Optional[Configuration]

        description : typing.Optional[str]
            Human-readable explanation of automation.

        enabled : typing.Optional[bool]
            Flag that indicates whether the rule should be evaluated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AutomationResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/eltako/automations/{encode_path_param(automation_guid)}",
            method="PUT",
            json={
                "configuration": convert_and_respect_annotation_metadata(
                    object_=configuration, annotation=Configuration, direction="write"
                ),
                "description": description,
                "enabled": enabled,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AutomationResponse,
                    parse_obj_as(
                        type_=AutomationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def services_automations_id_delete(
        self, automation_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Deletes a specific automation by the specified automationGuid provided through the uri of the request.

        For a detailed specification of the automation structured, please refer to the `services/eltako/automations:GET` endpoint.

        Parameters
        ----------
        automation_guid : str
            A globally unique identifier for an automation configuration within the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Generic Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"services/eltako/automations/{encode_path_param(automation_guid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
