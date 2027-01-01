

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawPaymentsCrossBorderSettlementClient, RawPaymentsCrossBorderSettlementClient


OMIT = typing.cast(typing.Any, ...)


class PaymentsCrossBorderSettlementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPaymentsCrossBorderSettlementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPaymentsCrossBorderSettlementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPaymentsCrossBorderSettlementClient
        """
        return self._raw_client

    def get_all_the_cross_border_settlement_configurations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> XbSettlementGetAllConfigsResponse:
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
        XbSettlementGetAllConfigsResponse
            Returns all the cross-border settlement configurations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_cross_border_settlement.get_all_the_cross_border_settlement_configurations()
        """
        _response = self._raw_client.get_all_the_cross_border_settlement_configurations(request_options=request_options)
        return _response.data

    def create_a_new_cross_border_settlement_configuration(
        self,
        *,
        name: str,
        corridor_id: XbSettlementCorridorId,
        steps: XbSettlementConfigStepsRecord,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> XbSettlementConfigCreationResponse:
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
        XbSettlementConfigCreationResponse
            Cross-border settlement configuration created successfully

        Examples
        --------
        from fern import FernApi, XbSettlementConfigStepsRecord, XbSettlementCorridorId

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_cross_border_settlement.create_a_new_cross_border_settlement_configuration(
            name="Flow Config Example",
            corridor_id=XbSettlementCorridorId.CO_US,
            steps=XbSettlementConfigStepsRecord(),
            conversion_slippage_basis_points=75,
        )
        """
        _response = self._raw_client.create_a_new_cross_border_settlement_configuration(
            name=name,
            corridor_id=corridor_id,
            steps=steps,
            conversion_slippage_basis_points=conversion_slippage_basis_points,
            request_options=request_options,
        )
        return _response.data

    def get_a_specific_cross_border_settlement_configuration(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> XbSettlementGetConfigResponse:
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
        XbSettlementGetConfigResponse
            Returns the requested cross-border settlement configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_cross_border_settlement.get_a_specific_cross_border_settlement_configuration(
            config_id="074791cc-ef32-4920-8373-95efbeea66c5",
        )
        """
        _response = self._raw_client.get_a_specific_cross_border_settlement_configuration(
            config_id, request_options=request_options
        )
        return _response.data

    def edit_a_cross_border_settlement_configuration(
        self,
        config_id: str,
        *,
        name: str,
        steps: XbSettlementConfigStepsRecord,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> XbSettlementConfigEditResponse:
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
        XbSettlementConfigEditResponse
            Cross-border settlement configuration edited successfully

        Examples
        --------
        from fern import FernApi, XbSettlementConfigStepsRecord

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_cross_border_settlement.edit_a_cross_border_settlement_configuration(
            config_id="074791cc-ef32-4920-8373-95efbeea66c5",
            name="Flow Config Example - Edited",
            steps=XbSettlementConfigStepsRecord(),
            conversion_slippage_basis_points=30,
        )
        """
        _response = self._raw_client.edit_a_cross_border_settlement_configuration(
            config_id,
            name=name,
            steps=steps,
            conversion_slippage_basis_points=conversion_slippage_basis_points,
            request_options=request_options,
        )
        return _response.data

    def delete_a_cross_border_settlement_configuration(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> XbSettlementConfigDeletionResponse:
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
        XbSettlementConfigDeletionResponse
            Cross-border settlement configuration deleted successfully. Returns the deleted configuration.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_cross_border_settlement.delete_a_cross_border_settlement_configuration(
            config_id="074791cc-ef32-4920-8373-95efbeea66c5",
        )
        """
        _response = self._raw_client.delete_a_cross_border_settlement_configuration(
            config_id, request_options=request_options
        )
        return _response.data

    def create_a_new_cross_border_settlement_flow(
        self, *, config_id: XbSettlementConfigId, amount: str, request_options: typing.Optional[RequestOptions] = None
    ) -> XbSettlementCreateFlowResponse:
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
        XbSettlementCreateFlowResponse
            Cross-border settlement flow created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_cross_border_settlement.create_a_new_cross_border_settlement_flow(
            config_id="a4b0a706-4578-4467-bd5b-a852761dd2aa",
            amount="100",
        )
        """
        _response = self._raw_client.create_a_new_cross_border_settlement_flow(
            config_id=config_id, amount=amount, request_options=request_options
        )
        return _response.data

    def get_specific_cross_border_settlement_flow_details(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> XbSettlementGetFlowResponse:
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
        XbSettlementGetFlowResponse
            Returns cross-border settlement flow details.
            For unexecuted flows, a preview object will return, showing the estimated time, amounts, and fees.
            Note that this data structure updates as the flow progresses, including the total fees (accumulated), state, and steps.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_cross_border_settlement.get_specific_cross_border_settlement_flow_details(
            flow_id="98fb5a8b-65ff-4f15-b89c-80910aedbfb3",
        )
        """
        _response = self._raw_client.get_specific_cross_border_settlement_flow_details(
            flow_id, request_options=request_options
        )
        return _response.data

    def execute_cross_border_settlement_flow(
        self,
        flow_id: str,
        *,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> XbSettlementFlowExecutionResponse:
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
        XbSettlementFlowExecutionResponse
            Cross-border settlement flow started to execute successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_cross_border_settlement.execute_cross_border_settlement_flow(
            flow_id="98fb5a8b-65ff-4f15-b89c-80910aedbfb3",
            conversion_slippage_basis_points=10,
        )
        """
        _response = self._raw_client.execute_cross_border_settlement_flow(
            flow_id, conversion_slippage_basis_points=conversion_slippage_basis_points, request_options=request_options
        )
        return _response.data


class AsyncPaymentsCrossBorderSettlementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPaymentsCrossBorderSettlementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPaymentsCrossBorderSettlementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPaymentsCrossBorderSettlementClient
        """
        return self._raw_client

    async def get_all_the_cross_border_settlement_configurations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> XbSettlementGetAllConfigsResponse:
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
        XbSettlementGetAllConfigsResponse
            Returns all the cross-border settlement configurations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_cross_border_settlement.get_all_the_cross_border_settlement_configurations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_the_cross_border_settlement_configurations(
            request_options=request_options
        )
        return _response.data

    async def create_a_new_cross_border_settlement_configuration(
        self,
        *,
        name: str,
        corridor_id: XbSettlementCorridorId,
        steps: XbSettlementConfigStepsRecord,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> XbSettlementConfigCreationResponse:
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
        XbSettlementConfigCreationResponse
            Cross-border settlement configuration created successfully

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            XbSettlementConfigStepsRecord,
            XbSettlementCorridorId,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_cross_border_settlement.create_a_new_cross_border_settlement_configuration(
                name="Flow Config Example",
                corridor_id=XbSettlementCorridorId.CO_US,
                steps=XbSettlementConfigStepsRecord(),
                conversion_slippage_basis_points=75,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_cross_border_settlement_configuration(
            name=name,
            corridor_id=corridor_id,
            steps=steps,
            conversion_slippage_basis_points=conversion_slippage_basis_points,
            request_options=request_options,
        )
        return _response.data

    async def get_a_specific_cross_border_settlement_configuration(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> XbSettlementGetConfigResponse:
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
        XbSettlementGetConfigResponse
            Returns the requested cross-border settlement configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_cross_border_settlement.get_a_specific_cross_border_settlement_configuration(
                config_id="074791cc-ef32-4920-8373-95efbeea66c5",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_specific_cross_border_settlement_configuration(
            config_id, request_options=request_options
        )
        return _response.data

    async def edit_a_cross_border_settlement_configuration(
        self,
        config_id: str,
        *,
        name: str,
        steps: XbSettlementConfigStepsRecord,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> XbSettlementConfigEditResponse:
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
        XbSettlementConfigEditResponse
            Cross-border settlement configuration edited successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, XbSettlementConfigStepsRecord

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_cross_border_settlement.edit_a_cross_border_settlement_configuration(
                config_id="074791cc-ef32-4920-8373-95efbeea66c5",
                name="Flow Config Example - Edited",
                steps=XbSettlementConfigStepsRecord(),
                conversion_slippage_basis_points=30,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_a_cross_border_settlement_configuration(
            config_id,
            name=name,
            steps=steps,
            conversion_slippage_basis_points=conversion_slippage_basis_points,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_cross_border_settlement_configuration(
        self, config_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> XbSettlementConfigDeletionResponse:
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
        XbSettlementConfigDeletionResponse
            Cross-border settlement configuration deleted successfully. Returns the deleted configuration.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_cross_border_settlement.delete_a_cross_border_settlement_configuration(
                config_id="074791cc-ef32-4920-8373-95efbeea66c5",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_cross_border_settlement_configuration(
            config_id, request_options=request_options
        )
        return _response.data

    async def create_a_new_cross_border_settlement_flow(
        self, *, config_id: XbSettlementConfigId, amount: str, request_options: typing.Optional[RequestOptions] = None
    ) -> XbSettlementCreateFlowResponse:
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
        XbSettlementCreateFlowResponse
            Cross-border settlement flow created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_cross_border_settlement.create_a_new_cross_border_settlement_flow(
                config_id="a4b0a706-4578-4467-bd5b-a852761dd2aa",
                amount="100",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_cross_border_settlement_flow(
            config_id=config_id, amount=amount, request_options=request_options
        )
        return _response.data

    async def get_specific_cross_border_settlement_flow_details(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> XbSettlementGetFlowResponse:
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
        XbSettlementGetFlowResponse
            Returns cross-border settlement flow details.
            For unexecuted flows, a preview object will return, showing the estimated time, amounts, and fees.
            Note that this data structure updates as the flow progresses, including the total fees (accumulated), state, and steps.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_cross_border_settlement.get_specific_cross_border_settlement_flow_details(
                flow_id="98fb5a8b-65ff-4f15-b89c-80910aedbfb3",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_specific_cross_border_settlement_flow_details(
            flow_id, request_options=request_options
        )
        return _response.data

    async def execute_cross_border_settlement_flow(
        self,
        flow_id: str,
        *,
        conversion_slippage_basis_points: typing.Optional[XbSettlementConversionSlippageBasisPoints] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> XbSettlementFlowExecutionResponse:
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
        XbSettlementFlowExecutionResponse
            Cross-border settlement flow started to execute successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_cross_border_settlement.execute_cross_border_settlement_flow(
                flow_id="98fb5a8b-65ff-4f15-b89c-80910aedbfb3",
                conversion_slippage_basis_points=10,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.execute_cross_border_settlement_flow(
            flow_id, conversion_slippage_basis_points=conversion_slippage_basis_points, request_options=request_options
        )
        return _response.data
