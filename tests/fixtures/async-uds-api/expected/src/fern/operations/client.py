

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.operation import Operation
from ..types.purchase_calc_response import PurchaseCalcResponse
from ..types.tag_id import TagId
from ..types.voucher_info import VoucherInfo
from .raw_client import AsyncRawOperationsClient, RawOperationsClient
from .types.create_operation_cashier import CreateOperationCashier
from .types.create_operation_participant import CreateOperationParticipant
from .types.create_operation_receipt import CreateOperationReceipt
from .types.create_voucher_cashier import CreateVoucherCashier
from .types.create_voucher_receipt import CreateVoucherReceipt
from .types.get_operations_response import GetOperationsResponse
from .types.post_operations_reward_response import PostOperationsRewardResponse
from .types.purchase_calc_request_participant import PurchaseCalcRequestParticipant
from .types.purchase_calc_request_receipt import PurchaseCalcRequestReceipt


OMIT = typing.cast(typing.Any, ...)


class OperationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOperationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOperationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOperationsClient
        """
        return self._raw_client

    def list_of_transactions(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetOperationsResponse:
        """
        Fetches list of company transactions.

        Parameters
        ----------
        max : typing.Optional[int]
            Limit number of results in response.

        offset : typing.Optional[int]
            Paginate results by given offset. Deprecated. Use cursor instead

        cursor : typing.Optional[str]
            Paginate results by cursor.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOperationsResponse
            List of transactions.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.operations.list_of_transactions()
        """
        _response = self._raw_client.list_of_transactions(
            max=max, offset=offset, cursor=cursor, request_options=request_options
        )
        return _response.data

    def create_transaction(
        self,
        *,
        receipt: CreateOperationReceipt,
        code: typing.Optional[str] = OMIT,
        participant: typing.Optional[CreateOperationParticipant] = OMIT,
        nonce: typing.Optional[str] = OMIT,
        cashier: typing.Optional[CreateOperationCashier] = OMIT,
        tags: typing.Optional[typing.Sequence[TagId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Transaction execution in UDS. Upon successful completion, the transaction will be displayed in the transaction history in UDS, and the administrator and user will receive a push notification of the purchase.

        ### Marketing policy

        It depends on the policy chosen by the company (`baseDiscountPolicy` field) in the company settings. Two values are possible:

        * `APPLY_DISCOUNT` — discount application to the bill amount: it allows the user to receive a discount in currency units, when the transaction is completed, in the amount indicated in `participant.discountRate` field in the user information;
        * `CHARGE_SCORES` — accrual of points. When the transaction is conducted, the user receives points in the amount specified in `participant.cashbackRate` field in the user information.

        ### Key aspects
        * Fields `total` and `points` shall come from user input but `cash` field shall be calculated using POST `/operations/calc`;
        * User may be identified with either payment code passed in parameter `code` or with user uid in parameter `participant → uid`
          or by user's phone number in parameter `participant → phone`;
          Difference between them is that with `participant → uid` is not permitted to redeem points;
          If given parameter is `participant → uid` then `points` shall be equal to `0.0`;
          Otherwise an error will occur with code `withdrawNotPermitted`;

        * Only one of the parameters needs to be sent: `code`, `phone number` or `UID`. ;
        * All numbers shall be rounded off to two decimal places as per the "round half up" method;
        * `cash`, `points` and `total` fields MUST correlate with marketing settings in UDS;
        * A `nonce` is an arbitrary number that can only be used once. It shall be used for purchase by phone number.
        * The `externalId` field is an id of the cashier performing the transaction. It should consist of Latin letters, numbers and symbols like `_`, `-`.
        * If a cash register transmits information about the cashier who performed the transaction, to view detailed information about the cashier, enable the "Employees" module.

        ### Errors
        Status | Error Code | Description
        ------ | ---------- | -----------
         `400` | badRequest | Form validation errors occurred. See JSON `errors` property for detailed information about errors.
         `400` |invalidChecksum| Given `total`, `cash` and `points` fields don't correlate with company marketing settings in UDS.
         `400 `|withdrawNotPermitted| Method was called with `participant → uid` parameter field doesn't equal to `0.0`.
         `400` |insufficientFunds| Given `points` value is greater than actual customer balance of points.
         `400` |discountLimitExceed| Given `points/total` rate is more than allowed by marketing settings.
         `400` |purchaseByPhoneDisabled| Trying to make purchase by phone number when it is disabled in company settings.|
         `401`|unauthorized|API key or company id are incorrect.|
         `404` |notFound| Customer with given code or ID is not found.|

        Parameters
        ----------
        receipt : CreateOperationReceipt
            Receipt information.

        code : typing.Optional[str]
            Payment code.

        participant : typing.Optional[CreateOperationParticipant]
            Customer information.

        nonce : typing.Optional[str]
            Transaction unique identifier (UUID).

        cashier : typing.Optional[CreateOperationCashier]
            Сashier information.

        tags : typing.Optional[typing.Sequence[TagId]]
            List of company tags ids to be set to customer. Value `null` means that customer tags will not be changed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Transaction.

        Examples
        --------
        from fern.operations import CreateOperationReceipt

        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.operations.create_transaction(
            receipt=CreateOperationReceipt(
                total=1.1,
                cash=1.1,
                points=1.1,
            ),
        )
        """
        _response = self._raw_client.create_transaction(
            receipt=receipt,
            code=code,
            participant=participant,
            nonce=nonce,
            cashier=cashier,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def get_transaction_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Operation:
        """
        Get transaction information.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Transaction.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.operations.get_transaction_information(
            id=1000000,
        )
        """
        _response = self._raw_client.get_transaction_information(id, request_options=request_options)
        return _response.data

    def create_voucher(
        self,
        *,
        receipt: CreateVoucherReceipt,
        nonce: typing.Optional[str] = OMIT,
        cashier: typing.Optional[CreateVoucherCashier] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoucherInfo:
        """
        Creation of a voucher for an operation in UDS. If successful, you will receive information for printing the code and a link to the graphic display of the QR code of the voucher on the check.

        ### Marketing policy

        A prerequisite for using this functionality is to configure the loyalty program module in the settings of the UDS Business administrative panel (https://admin.uds.app/). You need to specify `Accrue bonus points` in the settings block `Discount method`

        ### Errors

        Status | Error Code | Description
        ------ | ---------- | -----------
         `400` | invalidChecksum |  Discount method is not `CHARGE_SCORES`
         `400` | invalidChecksum |  Company charge scores rate is 0.
         `400` | invalidChecksum |  Given `total` less then or is equal to `skipLoyaltyTotal`. |

        Parameters
        ----------
        receipt : CreateVoucherReceipt
            Receipt information.

        nonce : typing.Optional[str]
            Nonce for voucher (UUID)

        cashier : typing.Optional[CreateVoucherCashier]
            Cashier information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoucherInfo
            Voucher.

        Examples
        --------
        from fern.operations import CreateVoucherReceipt

        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.operations.create_voucher(
            receipt=CreateVoucherReceipt(
                total=1.1,
            ),
        )
        """
        _response = self._raw_client.create_voucher(
            receipt=receipt, nonce=nonce, cashier=cashier, request_options=request_options
        )
        return _response.data

    def refund_transaction(
        self,
        id: int,
        *,
        partial_amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Refund transaction by its ID. If parameter attribute `partialAmount` is set, refund will be partial, otherwise invocation of this method will cause full refund.

        Parameters
        ----------
        id : int
            Object ID.

        partial_amount : typing.Optional[float]
            Refund amount.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            OK.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.operations.refund_transaction(
            id=1000000,
        )
        """
        _response = self._raw_client.refund_transaction(
            id, partial_amount=partial_amount, request_options=request_options
        )
        return _response.data

    def calculate_transaction_information(
        self,
        *,
        receipt: PurchaseCalcRequestReceipt,
        code: typing.Optional[str] = OMIT,
        participant: typing.Optional[PurchaseCalcRequestParticipant] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PurchaseCalcResponse:
        """
        Information on available points for deduction or discount rate (depending on bonus program settings), payable amount after applying discounts/rewards and number of points that will be accrued after transaction.

        Parameters
        ----------
        receipt : PurchaseCalcRequestReceipt
            Receipt information.

        code : typing.Optional[str]
            Payment code.

        participant : typing.Optional[PurchaseCalcRequestParticipant]
            Customer information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PurchaseCalcResponse
            Payment information

        Examples
        --------
        from fern.operations import PurchaseCalcRequestReceipt

        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.operations.calculate_transaction_information(
            receipt=PurchaseCalcRequestReceipt(
                total=1.1,
            ),
        )
        """
        _response = self._raw_client.calculate_transaction_information(
            receipt=receipt, code=code, participant=participant, request_options=request_options
        )
        return _response.data

    def rewarding_users_with_points_gift(
        self,
        *,
        points: float,
        participants: typing.Sequence[str],
        comment: typing.Optional[str] = OMIT,
        silent: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostOperationsRewardResponse:
        """
        Rewards are accrued asynchronously separately for each user.

        Parameters
        ----------
        points : float
            Number of points.

        participants : typing.Sequence[str]
            List of users ID in the company.

        comment : typing.Optional[str]
            Comment visible for users.

        silent : typing.Optional[bool]
            Do not send push notification to customer (default false).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOperationsRewardResponse
            Transaction information.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.operations.rewarding_users_with_points_gift(
            points=1.1,
            participants=["participants"],
        )
        """
        _response = self._raw_client.rewarding_users_with_points_gift(
            points=points, participants=participants, comment=comment, silent=silent, request_options=request_options
        )
        return _response.data


class AsyncOperationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOperationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOperationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOperationsClient
        """
        return self._raw_client

    async def list_of_transactions(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetOperationsResponse:
        """
        Fetches list of company transactions.

        Parameters
        ----------
        max : typing.Optional[int]
            Limit number of results in response.

        offset : typing.Optional[int]
            Paginate results by given offset. Deprecated. Use cursor instead

        cursor : typing.Optional[str]
            Paginate results by cursor.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOperationsResponse
            List of transactions.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.operations.list_of_transactions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_of_transactions(
            max=max, offset=offset, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def create_transaction(
        self,
        *,
        receipt: CreateOperationReceipt,
        code: typing.Optional[str] = OMIT,
        participant: typing.Optional[CreateOperationParticipant] = OMIT,
        nonce: typing.Optional[str] = OMIT,
        cashier: typing.Optional[CreateOperationCashier] = OMIT,
        tags: typing.Optional[typing.Sequence[TagId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Transaction execution in UDS. Upon successful completion, the transaction will be displayed in the transaction history in UDS, and the administrator and user will receive a push notification of the purchase.

        ### Marketing policy

        It depends on the policy chosen by the company (`baseDiscountPolicy` field) in the company settings. Two values are possible:

        * `APPLY_DISCOUNT` — discount application to the bill amount: it allows the user to receive a discount in currency units, when the transaction is completed, in the amount indicated in `participant.discountRate` field in the user information;
        * `CHARGE_SCORES` — accrual of points. When the transaction is conducted, the user receives points in the amount specified in `participant.cashbackRate` field in the user information.

        ### Key aspects
        * Fields `total` and `points` shall come from user input but `cash` field shall be calculated using POST `/operations/calc`;
        * User may be identified with either payment code passed in parameter `code` or with user uid in parameter `participant → uid`
          or by user's phone number in parameter `participant → phone`;
          Difference between them is that with `participant → uid` is not permitted to redeem points;
          If given parameter is `participant → uid` then `points` shall be equal to `0.0`;
          Otherwise an error will occur with code `withdrawNotPermitted`;

        * Only one of the parameters needs to be sent: `code`, `phone number` or `UID`. ;
        * All numbers shall be rounded off to two decimal places as per the "round half up" method;
        * `cash`, `points` and `total` fields MUST correlate with marketing settings in UDS;
        * A `nonce` is an arbitrary number that can only be used once. It shall be used for purchase by phone number.
        * The `externalId` field is an id of the cashier performing the transaction. It should consist of Latin letters, numbers and symbols like `_`, `-`.
        * If a cash register transmits information about the cashier who performed the transaction, to view detailed information about the cashier, enable the "Employees" module.

        ### Errors
        Status | Error Code | Description
        ------ | ---------- | -----------
         `400` | badRequest | Form validation errors occurred. See JSON `errors` property for detailed information about errors.
         `400` |invalidChecksum| Given `total`, `cash` and `points` fields don't correlate with company marketing settings in UDS.
         `400 `|withdrawNotPermitted| Method was called with `participant → uid` parameter field doesn't equal to `0.0`.
         `400` |insufficientFunds| Given `points` value is greater than actual customer balance of points.
         `400` |discountLimitExceed| Given `points/total` rate is more than allowed by marketing settings.
         `400` |purchaseByPhoneDisabled| Trying to make purchase by phone number when it is disabled in company settings.|
         `401`|unauthorized|API key or company id are incorrect.|
         `404` |notFound| Customer with given code or ID is not found.|

        Parameters
        ----------
        receipt : CreateOperationReceipt
            Receipt information.

        code : typing.Optional[str]
            Payment code.

        participant : typing.Optional[CreateOperationParticipant]
            Customer information.

        nonce : typing.Optional[str]
            Transaction unique identifier (UUID).

        cashier : typing.Optional[CreateOperationCashier]
            Сashier information.

        tags : typing.Optional[typing.Sequence[TagId]]
            List of company tags ids to be set to customer. Value `null` means that customer tags will not be changed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Transaction.

        Examples
        --------
        import asyncio

        from fern.operations import CreateOperationReceipt

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.operations.create_transaction(
                receipt=CreateOperationReceipt(
                    total=1.1,
                    cash=1.1,
                    points=1.1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_transaction(
            receipt=receipt,
            code=code,
            participant=participant,
            nonce=nonce,
            cashier=cashier,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def get_transaction_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Operation:
        """
        Get transaction information.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Transaction.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.operations.get_transaction_information(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_transaction_information(id, request_options=request_options)
        return _response.data

    async def create_voucher(
        self,
        *,
        receipt: CreateVoucherReceipt,
        nonce: typing.Optional[str] = OMIT,
        cashier: typing.Optional[CreateVoucherCashier] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoucherInfo:
        """
        Creation of a voucher for an operation in UDS. If successful, you will receive information for printing the code and a link to the graphic display of the QR code of the voucher on the check.

        ### Marketing policy

        A prerequisite for using this functionality is to configure the loyalty program module in the settings of the UDS Business administrative panel (https://admin.uds.app/). You need to specify `Accrue bonus points` in the settings block `Discount method`

        ### Errors

        Status | Error Code | Description
        ------ | ---------- | -----------
         `400` | invalidChecksum |  Discount method is not `CHARGE_SCORES`
         `400` | invalidChecksum |  Company charge scores rate is 0.
         `400` | invalidChecksum |  Given `total` less then or is equal to `skipLoyaltyTotal`. |

        Parameters
        ----------
        receipt : CreateVoucherReceipt
            Receipt information.

        nonce : typing.Optional[str]
            Nonce for voucher (UUID)

        cashier : typing.Optional[CreateVoucherCashier]
            Cashier information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoucherInfo
            Voucher.

        Examples
        --------
        import asyncio

        from fern.operations import CreateVoucherReceipt

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.operations.create_voucher(
                receipt=CreateVoucherReceipt(
                    total=1.1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_voucher(
            receipt=receipt, nonce=nonce, cashier=cashier, request_options=request_options
        )
        return _response.data

    async def refund_transaction(
        self,
        id: int,
        *,
        partial_amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Refund transaction by its ID. If parameter attribute `partialAmount` is set, refund will be partial, otherwise invocation of this method will cause full refund.

        Parameters
        ----------
        id : int
            Object ID.

        partial_amount : typing.Optional[float]
            Refund amount.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.operations.refund_transaction(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refund_transaction(
            id, partial_amount=partial_amount, request_options=request_options
        )
        return _response.data

    async def calculate_transaction_information(
        self,
        *,
        receipt: PurchaseCalcRequestReceipt,
        code: typing.Optional[str] = OMIT,
        participant: typing.Optional[PurchaseCalcRequestParticipant] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PurchaseCalcResponse:
        """
        Information on available points for deduction or discount rate (depending on bonus program settings), payable amount after applying discounts/rewards and number of points that will be accrued after transaction.

        Parameters
        ----------
        receipt : PurchaseCalcRequestReceipt
            Receipt information.

        code : typing.Optional[str]
            Payment code.

        participant : typing.Optional[PurchaseCalcRequestParticipant]
            Customer information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PurchaseCalcResponse
            Payment information

        Examples
        --------
        import asyncio

        from fern.operations import PurchaseCalcRequestReceipt

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.operations.calculate_transaction_information(
                receipt=PurchaseCalcRequestReceipt(
                    total=1.1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.calculate_transaction_information(
            receipt=receipt, code=code, participant=participant, request_options=request_options
        )
        return _response.data

    async def rewarding_users_with_points_gift(
        self,
        *,
        points: float,
        participants: typing.Sequence[str],
        comment: typing.Optional[str] = OMIT,
        silent: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostOperationsRewardResponse:
        """
        Rewards are accrued asynchronously separately for each user.

        Parameters
        ----------
        points : float
            Number of points.

        participants : typing.Sequence[str]
            List of users ID in the company.

        comment : typing.Optional[str]
            Comment visible for users.

        silent : typing.Optional[bool]
            Do not send push notification to customer (default false).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOperationsRewardResponse
            Transaction information.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.operations.rewarding_users_with_points_gift(
                points=1.1,
                participants=["participants"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rewarding_users_with_points_gift(
            points=points, participants=participants, comment=comment, silent=silent, request_options=request_options
        )
        return _response.data
