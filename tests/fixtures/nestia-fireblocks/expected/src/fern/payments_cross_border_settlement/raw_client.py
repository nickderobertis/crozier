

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
from ..errors.server_error import ServerError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.xb_settlement_config_creation_response import XbSettlementConfigCreationResponse
from ..types.xb_settlement_config_deletion_response import XbSettlementConfigDeletionResponse
from ..types.xb_settlement_config_edit_response import XbSettlementConfigEditResponse
from ..types.xb_settlement_config_id import XbSettlementConfigId
from ..types.xb_settlement_config_steps_record import XbSettlementConfigStepsRecord
from ..types.xb_settlement_conversion_slippage_basis_points import XbSettlementConversionSlippageBasisPoints
from ..types.xb_settlement_corridor_id import XbSettlementCorridorId
from ..types.xb_settlement_create_flow_response import XbSettlementCreateFlowResponse
from ..types.xb_settlement_flow_execution_response import XbSettlementFlowExecutionResponse
from ..types.xb_settlement_get_all_configs_response import XbSettlementGetAllConfigsResponse
from ..types.xb_settlement_get_config_response import XbSettlementGetConfigResponse
from ..types.xb_settlement_get_flow_response import XbSettlementGetFlowResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPaymentsCrossBorderSettlementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_the_cross_border_settlement_configurations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[XbSettlementGetAllConfigsResponse]:
        """
        Get all the cross-border settlement configurations. </br>
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[XbSettlementGetAllConfigsResponse]
            Returns all the cross-border settlement configurations
        """
        _response = self._client_wrapper.httpx_client.request(
            "payments/xb-settlements/configs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    XbSettlementGetAllConfigsResponse,
                    parse_obj_as(
                        type_=XbSettlementGetAllConfigsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_a_new_cross_border_settlement_configuration(
        self,
        *,
        name: str,
        corridor_id: XbSettlementCorridorId,
        steps: XbSettlementConfigStepsRecord,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[XbSettlementConfigCreationResponse]:
        """
        <u><b>Create a new cross-border settlement configuration. </u></b></br>Configurations define the default assets, on-ramps, and off-ramps to use for the cross-border settlement. </br>
        A configuration must contain at least two steps - `ON_RAMP` and `VAULT_ACCOUNT`. </br>
        All other steps (e.g., `OFF_RAMP`, `FIAT_DESTINATION`, etc.) are optional. </br>
        Every step must include the `accountId` to be used, while `inputAssetId` and `outputAssetId` are optional.
        If those are not provided, a default value will be used from the Corridor Settings.</br>
        If the inputAssetId or the outputAssetId is provided for one of the objects, all assets in the objects must be consistent. For example, if the output asset of ON_RAMP is XLM_USDC_5F3T, then the input asset of the VAULT_ACCOUNT must also be XLM_USDC_5F3T..</br>
        You can set a slippage amount for your configuration. Slippage is defined by basis points (bps). This value can be overloaded on execution. If you do not configure a slippage amount, the default slippage of 10000 bps (10%) is used. </br>
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        name : str
            The name for the cross-border settlement configuration

        corridor_id : XbSettlementCorridorId

        steps : XbSettlementConfigStepsRecord

        conversion_slippage_basis_points : typing.Optional[XbSettlementConversionSlippageBasisPoints]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[XbSettlementConfigCreationResponse]
            Cross-border settlement configuration created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "payments/xb-settlements/configs",
            method="POST",
            json={
                "name": name,
                "corridorId": corridor_id,
                "steps": convert_and_respect_annotation_metadata(
                    object_=steps, annotation=XbSettlementConfigStepsRecord, direction="write"
                ),
                "conversionSlippageBasisPoints": conversion_slippage_basis_points,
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
                    XbSettlementConfigCreationResponse,
                    parse_obj_as(
                        type_=XbSettlementConfigCreationResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_a_specific_cross_border_settlement_configuration(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[XbSettlementGetConfigResponse]:
        """
        Get a specific cross-border settlement configuration.</br>
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        config_id : str
            The cross-border settlement configuration ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[XbSettlementGetConfigResponse]
            Returns the requested cross-border settlement configuration
        """
        _response = self._client_wrapper.httpx_client.request(
            f"payments/xb-settlements/configs/{encode_path_param(config_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    XbSettlementGetConfigResponse,
                    parse_obj_as(
                        type_=XbSettlementGetConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def edit_a_cross_border_settlement_configuration(
        self,
        config_id: str,
        *,
        name: str,
        steps: XbSettlementConfigStepsRecord,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[XbSettlementConfigEditResponse]:
        """
        Edit a cross-border settlement configuration.
        Editing a configuration does not affect previously executed flows that used the configuration.
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        config_id : str
            The cross-border settlement configuration ID.

        name : str
            The name for the cross-border settlement configuration

        steps : XbSettlementConfigStepsRecord

        conversion_slippage_basis_points : typing.Optional[XbSettlementConversionSlippageBasisPoints]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[XbSettlementConfigEditResponse]
            Cross-border settlement configuration edited successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"payments/xb-settlements/configs/{encode_path_param(config_id)}",
            method="PUT",
            json={
                "name": name,
                "steps": convert_and_respect_annotation_metadata(
                    object_=steps, annotation=XbSettlementConfigStepsRecord, direction="write"
                ),
                "conversionSlippageBasisPoints": conversion_slippage_basis_points,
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
                    XbSettlementConfigEditResponse,
                    parse_obj_as(
                        type_=XbSettlementConfigEditResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_a_cross_border_settlement_configuration(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[XbSettlementConfigDeletionResponse]:
        """
        Delete a cross-border settlement configuration.
        This does not delete or remove previously executed flows that used this configuration.
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        config_id : str
            The cross-border settlement configuration ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[XbSettlementConfigDeletionResponse]
            Cross-border settlement configuration deleted successfully. Returns the deleted configuration.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"payments/xb-settlements/configs/{encode_path_param(config_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    XbSettlementConfigDeletionResponse,
                    parse_obj_as(
                        type_=XbSettlementConfigDeletionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_a_new_cross_border_settlement_flow(
        self, *, config_id: XbSettlementConfigId, amount: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[XbSettlementCreateFlowResponse]:
        """
        Create a cross-border flow (based on a cross-border configuration) with an amount to transfer.
        The assetId is defined by the cross-border configuration.
        Creating a flow triggers a calculation of the flow estimations, including FX rates, times, and fees based on the amount provided.
        Creating a cross-border flow will not execute the flow.

        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        config_id : XbSettlementConfigId

        amount : str
            The amount to transfer in this cross-border flow. The type of asset is defined by the cross-border settlement configuration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[XbSettlementCreateFlowResponse]
            Cross-border settlement flow created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "payments/xb-settlements/flows",
            method="POST",
            json={
                "configId": config_id,
                "amount": amount,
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
                    XbSettlementCreateFlowResponse,
                    parse_obj_as(
                        type_=XbSettlementCreateFlowResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_specific_cross_border_settlement_flow_details(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[XbSettlementGetFlowResponse]:
        """
        Gets details for a specific cross-border settlement flow
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        flow_id : str
            The cross-border settlement flow ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[XbSettlementGetFlowResponse]
            Returns cross-border settlement flow details.
            For unexecuted flows, a preview object will return, showing the estimated time, amounts, and fees.
            Note that this data structure updates as the flow progresses, including the total fees (accumulated), state, and steps.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"payments/xb-settlements/flows/{encode_path_param(flow_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    XbSettlementGetFlowResponse,
                    parse_obj_as(
                        type_=XbSettlementGetFlowResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def execute_cross_border_settlement_flow(
        self,
        flow_id: str,
        *,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[XbSettlementFlowExecutionResponse]:
        """
        Send a payment flow with 'flowId' for execution.
        If a differet slippage configuraion is needed for this execution than configured in the flow configuration, the request body must define the desired slippage configuration for this execution.

        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        flow_id : str
            The cross-border settlement flow ID.

        conversion_slippage_basis_points : typing.Optional[XbSettlementConversionSlippageBasisPoints]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[XbSettlementFlowExecutionResponse]
            Cross-border settlement flow started to execute successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"payments/xb-settlements/flows/{encode_path_param(flow_id)}/actions/execute",
            method="POST",
            json={
                "conversionSlippageBasisPoints": conversion_slippage_basis_points,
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
                    XbSettlementFlowExecutionResponse,
                    parse_obj_as(
                        type_=XbSettlementFlowExecutionResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawPaymentsCrossBorderSettlementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_the_cross_border_settlement_configurations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[XbSettlementGetAllConfigsResponse]:
        """
        Get all the cross-border settlement configurations. </br>
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[XbSettlementGetAllConfigsResponse]
            Returns all the cross-border settlement configurations
        """
        _response = await self._client_wrapper.httpx_client.request(
            "payments/xb-settlements/configs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    XbSettlementGetAllConfigsResponse,
                    parse_obj_as(
                        type_=XbSettlementGetAllConfigsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_a_new_cross_border_settlement_configuration(
        self,
        *,
        name: str,
        corridor_id: XbSettlementCorridorId,
        steps: XbSettlementConfigStepsRecord,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[XbSettlementConfigCreationResponse]:
        """
        <u><b>Create a new cross-border settlement configuration. </u></b></br>Configurations define the default assets, on-ramps, and off-ramps to use for the cross-border settlement. </br>
        A configuration must contain at least two steps - `ON_RAMP` and `VAULT_ACCOUNT`. </br>
        All other steps (e.g., `OFF_RAMP`, `FIAT_DESTINATION`, etc.) are optional. </br>
        Every step must include the `accountId` to be used, while `inputAssetId` and `outputAssetId` are optional.
        If those are not provided, a default value will be used from the Corridor Settings.</br>
        If the inputAssetId or the outputAssetId is provided for one of the objects, all assets in the objects must be consistent. For example, if the output asset of ON_RAMP is XLM_USDC_5F3T, then the input asset of the VAULT_ACCOUNT must also be XLM_USDC_5F3T..</br>
        You can set a slippage amount for your configuration. Slippage is defined by basis points (bps). This value can be overloaded on execution. If you do not configure a slippage amount, the default slippage of 10000 bps (10%) is used. </br>
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        name : str
            The name for the cross-border settlement configuration

        corridor_id : XbSettlementCorridorId

        steps : XbSettlementConfigStepsRecord

        conversion_slippage_basis_points : typing.Optional[XbSettlementConversionSlippageBasisPoints]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[XbSettlementConfigCreationResponse]
            Cross-border settlement configuration created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "payments/xb-settlements/configs",
            method="POST",
            json={
                "name": name,
                "corridorId": corridor_id,
                "steps": convert_and_respect_annotation_metadata(
                    object_=steps, annotation=XbSettlementConfigStepsRecord, direction="write"
                ),
                "conversionSlippageBasisPoints": conversion_slippage_basis_points,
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
                    XbSettlementConfigCreationResponse,
                    parse_obj_as(
                        type_=XbSettlementConfigCreationResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_a_specific_cross_border_settlement_configuration(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[XbSettlementGetConfigResponse]:
        """
        Get a specific cross-border settlement configuration.</br>
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        config_id : str
            The cross-border settlement configuration ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[XbSettlementGetConfigResponse]
            Returns the requested cross-border settlement configuration
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"payments/xb-settlements/configs/{encode_path_param(config_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    XbSettlementGetConfigResponse,
                    parse_obj_as(
                        type_=XbSettlementGetConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def edit_a_cross_border_settlement_configuration(
        self,
        config_id: str,
        *,
        name: str,
        steps: XbSettlementConfigStepsRecord,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[XbSettlementConfigEditResponse]:
        """
        Edit a cross-border settlement configuration.
        Editing a configuration does not affect previously executed flows that used the configuration.
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        config_id : str
            The cross-border settlement configuration ID.

        name : str
            The name for the cross-border settlement configuration

        steps : XbSettlementConfigStepsRecord

        conversion_slippage_basis_points : typing.Optional[XbSettlementConversionSlippageBasisPoints]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[XbSettlementConfigEditResponse]
            Cross-border settlement configuration edited successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"payments/xb-settlements/configs/{encode_path_param(config_id)}",
            method="PUT",
            json={
                "name": name,
                "steps": convert_and_respect_annotation_metadata(
                    object_=steps, annotation=XbSettlementConfigStepsRecord, direction="write"
                ),
                "conversionSlippageBasisPoints": conversion_slippage_basis_points,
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
                    XbSettlementConfigEditResponse,
                    parse_obj_as(
                        type_=XbSettlementConfigEditResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_a_cross_border_settlement_configuration(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[XbSettlementConfigDeletionResponse]:
        """
        Delete a cross-border settlement configuration.
        This does not delete or remove previously executed flows that used this configuration.
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        config_id : str
            The cross-border settlement configuration ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[XbSettlementConfigDeletionResponse]
            Cross-border settlement configuration deleted successfully. Returns the deleted configuration.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"payments/xb-settlements/configs/{encode_path_param(config_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    XbSettlementConfigDeletionResponse,
                    parse_obj_as(
                        type_=XbSettlementConfigDeletionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_a_new_cross_border_settlement_flow(
        self, *, config_id: XbSettlementConfigId, amount: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[XbSettlementCreateFlowResponse]:
        """
        Create a cross-border flow (based on a cross-border configuration) with an amount to transfer.
        The assetId is defined by the cross-border configuration.
        Creating a flow triggers a calculation of the flow estimations, including FX rates, times, and fees based on the amount provided.
        Creating a cross-border flow will not execute the flow.

        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        config_id : XbSettlementConfigId

        amount : str
            The amount to transfer in this cross-border flow. The type of asset is defined by the cross-border settlement configuration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[XbSettlementCreateFlowResponse]
            Cross-border settlement flow created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "payments/xb-settlements/flows",
            method="POST",
            json={
                "configId": config_id,
                "amount": amount,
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
                    XbSettlementCreateFlowResponse,
                    parse_obj_as(
                        type_=XbSettlementCreateFlowResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_specific_cross_border_settlement_flow_details(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[XbSettlementGetFlowResponse]:
        """
        Gets details for a specific cross-border settlement flow
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        flow_id : str
            The cross-border settlement flow ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[XbSettlementGetFlowResponse]
            Returns cross-border settlement flow details.
            For unexecuted flows, a preview object will return, showing the estimated time, amounts, and fees.
            Note that this data structure updates as the flow progresses, including the total fees (accumulated), state, and steps.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"payments/xb-settlements/flows/{encode_path_param(flow_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    XbSettlementGetFlowResponse,
                    parse_obj_as(
                        type_=XbSettlementGetFlowResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def execute_cross_border_settlement_flow(
        self,
        flow_id: str,
        *,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[XbSettlementFlowExecutionResponse]:
        """
        Send a payment flow with 'flowId' for execution.
        If a differet slippage configuraion is needed for this execution than configured in the flow configuration, the request body must define the desired slippage configuration for this execution.

        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
        These endpoints are currently in beta and might be subject to changes.
        If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        flow_id : str
            The cross-border settlement flow ID.

        conversion_slippage_basis_points : typing.Optional[XbSettlementConversionSlippageBasisPoints]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[XbSettlementFlowExecutionResponse]
            Cross-border settlement flow started to execute successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"payments/xb-settlements/flows/{encode_path_param(flow_id)}/actions/execute",
            method="POST",
            json={
                "conversionSlippageBasisPoints": conversion_slippage_basis_points,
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
                    XbSettlementFlowExecutionResponse,
                    parse_obj_as(
                        type_=XbSettlementFlowExecutionResponse,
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
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
