

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dispatch_payout_response import DispatchPayoutResponse
from ..types.payment_account import PaymentAccount
from ..types.payout_instruction import PayoutInstruction
from ..types.payout_response import PayoutResponse
from .raw_client import AsyncRawPaymentsPayoutClient, RawPaymentsPayoutClient


OMIT = typing.cast(typing.Any, ...)


class PaymentsPayoutClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPaymentsPayoutClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPaymentsPayoutClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPaymentsPayoutClient
        """
        return self._raw_client

    def create_a_payout_instruction_set(
        self,
        *,
        payment_account: PaymentAccount,
        instruction_set: typing.Sequence[PayoutInstruction],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PayoutResponse:
        """
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoints include APIs available only for customers with Payments Engine enabled on their accounts. </br>
        </br>These endpoints are currently in beta and might be subject to changes.</br>
        </br>If you want to learn more about Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or email CSM@fireblocks.com. </br>
        </br> <b u>Create a payout instruction set.</b> </u></br>
        A payout instruction set is a set of instructions for distributing payments from a single payment account to a list of payee accounts. </br>
        The instruction set defines: </br>
        <ul>
        <li>the payment account and its account type (vault, exchange, or fiat). </li>
        <li>the account type (vault account, exchange account, whitelisted address, network connection, fiat account, or merchant account), the amount, and the asset of payment for each payee account.</li>
        </ul>

        Parameters
        ----------
        payment_account : PaymentAccount

        instruction_set : typing.Sequence[PayoutInstruction]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayoutResponse
            The payout instruction set creation succeeded and returns the generated instruction set with a unique payout IDThe payout ID will be used for executing the payout and checking the payout status.

        Examples
        --------
        from fern import (
            FernApi,
            InstructionAmount,
            PayeeAccount,
            PayeeAccountType,
            PaymentAccount,
            PaymentAccountType,
            PayoutInstruction,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_payout.create_a_payout_instruction_set(
            payment_account=PaymentAccount(
                id="EX_SUB3",
                type=PaymentAccountType.EXCHANGE_ACCOUNT,
            ),
            instruction_set=[
                PayoutInstruction(
                    payee_account=PayeeAccount(
                        id="bef85a1c-b605-4b2e-bdb5-2d400f4d0bf3",
                        type=PayeeAccountType.EXTERNAL_WALLET,
                    ),
                    amount=InstructionAmount(
                        amount="43",
                        asset_id="USDC",
                    ),
                ),
                PayoutInstruction(
                    payee_account=PayeeAccount(
                        id="3adc1f92-e791-44a8-9aee-7f31c2108b78",
                        type=PayeeAccountType.NETWORK_CONNECTION,
                    ),
                    amount=InstructionAmount(
                        amount="4423",
                        asset_id="USDC",
                    ),
                ),
            ],
        )
        """
        _response = self._raw_client.create_a_payout_instruction_set(
            payment_account=payment_account, instruction_set=instruction_set, request_options=request_options
        )
        return _response.data

    def execute_a_payout_instruction_set(
        self, payout_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DispatchPayoutResponse:
        """
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoints include APIs available only for customers with Payments Engine enabled on their accounts. </br>
        </br>These endpoints are currently in beta and might be subject to changes.</br>
        </br>If you want to learn more about Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or email CSM@fireblocks.com. </br>
        </br><b u>Execute a payout instruction set.</b> </u> </br>
        </br>The instruction set will be verified and executed.</br>
        <b><u>Source locking</br></b> </u>
        If you are executing a payout instruction set from a payment account with an already active payout the active payout will complete before the new payout instruction set can be executed. </br>
        You cannot execute the same payout instruction set more than once.

        Parameters
        ----------
        payout_id : str
            the payout id received from the creation of the payout instruction set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DispatchPayoutResponse
            Executed the payout instruction set

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_payout.execute_a_payout_instruction_set(
            payout_id="1fe3b61f-7e1f-4a19-aff0-4f0a524d44d7",
        )
        """
        _response = self._raw_client.execute_a_payout_instruction_set(payout_id, request_options=request_options)
        return _response.data

    def get_the_status_of_a_payout_instruction_set(
        self, payout_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PayoutResponse:
        """
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoints include APIs available only for customers with Payments Engine enabled on their accounts. </br>
        </br>These endpoints are currently in beta and might be subject to changes.</br>
        </br>If you want to learn more about Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or email CSM@fireblocks.com. </br>

        Parameters
        ----------
        payout_id : str
            the payout id received from the creation of the payout instruction set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayoutResponse
            Returns the current status of the payout instruction set, including the status of each payout instruction and the transactions created in the process.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payments_payout.get_the_status_of_a_payout_instruction_set(
            payout_id="1fe3b61f-7e1f-4a19-aff0-4f0a524d44d7",
        )
        """
        _response = self._raw_client.get_the_status_of_a_payout_instruction_set(
            payout_id, request_options=request_options
        )
        return _response.data


class AsyncPaymentsPayoutClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPaymentsPayoutClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPaymentsPayoutClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPaymentsPayoutClient
        """
        return self._raw_client

    async def create_a_payout_instruction_set(
        self,
        *,
        payment_account: PaymentAccount,
        instruction_set: typing.Sequence[PayoutInstruction],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PayoutResponse:
        """
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoints include APIs available only for customers with Payments Engine enabled on their accounts. </br>
        </br>These endpoints are currently in beta and might be subject to changes.</br>
        </br>If you want to learn more about Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or email CSM@fireblocks.com. </br>
        </br> <b u>Create a payout instruction set.</b> </u></br>
        A payout instruction set is a set of instructions for distributing payments from a single payment account to a list of payee accounts. </br>
        The instruction set defines: </br>
        <ul>
        <li>the payment account and its account type (vault, exchange, or fiat). </li>
        <li>the account type (vault account, exchange account, whitelisted address, network connection, fiat account, or merchant account), the amount, and the asset of payment for each payee account.</li>
        </ul>

        Parameters
        ----------
        payment_account : PaymentAccount

        instruction_set : typing.Sequence[PayoutInstruction]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayoutResponse
            The payout instruction set creation succeeded and returns the generated instruction set with a unique payout IDThe payout ID will be used for executing the payout and checking the payout status.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            InstructionAmount,
            PayeeAccount,
            PayeeAccountType,
            PaymentAccount,
            PaymentAccountType,
            PayoutInstruction,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_payout.create_a_payout_instruction_set(
                payment_account=PaymentAccount(
                    id="EX_SUB3",
                    type=PaymentAccountType.EXCHANGE_ACCOUNT,
                ),
                instruction_set=[
                    PayoutInstruction(
                        payee_account=PayeeAccount(
                            id="bef85a1c-b605-4b2e-bdb5-2d400f4d0bf3",
                            type=PayeeAccountType.EXTERNAL_WALLET,
                        ),
                        amount=InstructionAmount(
                            amount="43",
                            asset_id="USDC",
                        ),
                    ),
                    PayoutInstruction(
                        payee_account=PayeeAccount(
                            id="3adc1f92-e791-44a8-9aee-7f31c2108b78",
                            type=PayeeAccountType.NETWORK_CONNECTION,
                        ),
                        amount=InstructionAmount(
                            amount="4423",
                            asset_id="USDC",
                        ),
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_payout_instruction_set(
            payment_account=payment_account, instruction_set=instruction_set, request_options=request_options
        )
        return _response.data

    async def execute_a_payout_instruction_set(
        self, payout_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DispatchPayoutResponse:
        """
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoints include APIs available only for customers with Payments Engine enabled on their accounts. </br>
        </br>These endpoints are currently in beta and might be subject to changes.</br>
        </br>If you want to learn more about Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or email CSM@fireblocks.com. </br>
        </br><b u>Execute a payout instruction set.</b> </u> </br>
        </br>The instruction set will be verified and executed.</br>
        <b><u>Source locking</br></b> </u>
        If you are executing a payout instruction set from a payment account with an already active payout the active payout will complete before the new payout instruction set can be executed. </br>
        You cannot execute the same payout instruction set more than once.

        Parameters
        ----------
        payout_id : str
            the payout id received from the creation of the payout instruction set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DispatchPayoutResponse
            Executed the payout instruction set

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_payout.execute_a_payout_instruction_set(
                payout_id="1fe3b61f-7e1f-4a19-aff0-4f0a524d44d7",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.execute_a_payout_instruction_set(payout_id, request_options=request_options)
        return _response.data

    async def get_the_status_of_a_payout_instruction_set(
        self, payout_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PayoutResponse:
        """
        **Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoints include APIs available only for customers with Payments Engine enabled on their accounts. </br>
        </br>These endpoints are currently in beta and might be subject to changes.</br>
        </br>If you want to learn more about Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or email CSM@fireblocks.com. </br>

        Parameters
        ----------
        payout_id : str
            the payout id received from the creation of the payout instruction set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayoutResponse
            Returns the current status of the payout instruction set, including the status of each payout instruction and the transactions created in the process.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payments_payout.get_the_status_of_a_payout_instruction_set(
                payout_id="1fe3b61f-7e1f-4a19-aff0-4f0a524d44d7",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_the_status_of_a_payout_instruction_set(
            payout_id, request_options=request_options
        )
        return _response.data
