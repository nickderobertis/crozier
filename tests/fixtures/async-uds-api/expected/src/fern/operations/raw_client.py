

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
from ..types.operation import Operation
from ..types.purchase_calc_response import PurchaseCalcResponse
from ..types.tag_id import TagId
from ..types.voucher_info import VoucherInfo
from .types.create_operation_cashier import CreateOperationCashier
from .types.create_operation_participant import CreateOperationParticipant
from .types.create_operation_receipt import CreateOperationReceipt
from .types.create_voucher_cashier import CreateVoucherCashier
from .types.create_voucher_receipt import CreateVoucherReceipt
from .types.get_operations_response import GetOperationsResponse
from .types.post_operations_reward_response import PostOperationsRewardResponse
from .types.purchase_calc_request_participant import PurchaseCalcRequestParticipant
from .types.purchase_calc_request_receipt import PurchaseCalcRequestReceipt
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOperationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_of_transactions(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetOperationsResponse]:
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
        HttpResponse[GetOperationsResponse]
            List of transactions.
        """
        _response = self._client_wrapper.httpx_client.request(
            "operations",
            method="GET",
            params={
                "max": max,
                "offset": offset,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetOperationsResponse,
                    parse_obj_as(
                        type_=GetOperationsResponse,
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
    ) -> HttpResponse[Operation]:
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
        HttpResponse[Operation]
            Transaction.
        """
        _response = self._client_wrapper.httpx_client.request(
            "operations",
            method="POST",
            json={
                "code": code,
                "participant": convert_and_respect_annotation_metadata(
                    object_=participant, annotation=typing.Optional[CreateOperationParticipant], direction="write"
                ),
                "nonce": nonce,
                "cashier": convert_and_respect_annotation_metadata(
                    object_=cashier, annotation=typing.Optional[CreateOperationCashier], direction="write"
                ),
                "receipt": convert_and_respect_annotation_metadata(
                    object_=receipt, annotation=CreateOperationReceipt, direction="write"
                ),
                "tags": tags,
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    def get_transaction_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Operation]:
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
        HttpResponse[Operation]
            Transaction.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    def create_voucher(
        self,
        *,
        receipt: CreateVoucherReceipt,
        nonce: typing.Optional[str] = OMIT,
        cashier: typing.Optional[CreateVoucherCashier] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VoucherInfo]:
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
        HttpResponse[VoucherInfo]
            Voucher.
        """
        _response = self._client_wrapper.httpx_client.request(
            "operations/voucher",
            method="POST",
            json={
                "nonce": nonce,
                "cashier": convert_and_respect_annotation_metadata(
                    object_=cashier, annotation=typing.Optional[CreateVoucherCashier], direction="write"
                ),
                "receipt": convert_and_respect_annotation_metadata(
                    object_=receipt, annotation=CreateVoucherReceipt, direction="write"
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
                _data = typing.cast(
                    VoucherInfo,
                    parse_obj_as(
                        type_=VoucherInfo,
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

    def refund_transaction(
        self,
        id: int,
        *,
        partial_amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Operation]:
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
        HttpResponse[Operation]
            OK.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id)}/refund",
            method="POST",
            json={
                "partialAmount": partial_amount,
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    def calculate_transaction_information(
        self,
        *,
        receipt: PurchaseCalcRequestReceipt,
        code: typing.Optional[str] = OMIT,
        participant: typing.Optional[PurchaseCalcRequestParticipant] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PurchaseCalcResponse]:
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
        HttpResponse[PurchaseCalcResponse]
            Payment information
        """
        _response = self._client_wrapper.httpx_client.request(
            "operations/calc",
            method="POST",
            json={
                "code": code,
                "participant": convert_and_respect_annotation_metadata(
                    object_=participant, annotation=typing.Optional[PurchaseCalcRequestParticipant], direction="write"
                ),
                "receipt": convert_and_respect_annotation_metadata(
                    object_=receipt, annotation=PurchaseCalcRequestReceipt, direction="write"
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
                _data = typing.cast(
                    PurchaseCalcResponse,
                    parse_obj_as(
                        type_=PurchaseCalcResponse,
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

    def rewarding_users_with_points_gift(
        self,
        *,
        points: float,
        participants: typing.Sequence[str],
        comment: typing.Optional[str] = OMIT,
        silent: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostOperationsRewardResponse]:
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
        HttpResponse[PostOperationsRewardResponse]
            Transaction information.
        """
        _response = self._client_wrapper.httpx_client.request(
            "operations/reward",
            method="POST",
            json={
                "points": points,
                "comment": comment,
                "participants": participants,
                "silent": silent,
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
                    PostOperationsRewardResponse,
                    parse_obj_as(
                        type_=PostOperationsRewardResponse,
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


class AsyncRawOperationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_of_transactions(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetOperationsResponse]:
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
        AsyncHttpResponse[GetOperationsResponse]
            List of transactions.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "operations",
            method="GET",
            params={
                "max": max,
                "offset": offset,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetOperationsResponse,
                    parse_obj_as(
                        type_=GetOperationsResponse,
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
    ) -> AsyncHttpResponse[Operation]:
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
        AsyncHttpResponse[Operation]
            Transaction.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "operations",
            method="POST",
            json={
                "code": code,
                "participant": convert_and_respect_annotation_metadata(
                    object_=participant, annotation=typing.Optional[CreateOperationParticipant], direction="write"
                ),
                "nonce": nonce,
                "cashier": convert_and_respect_annotation_metadata(
                    object_=cashier, annotation=typing.Optional[CreateOperationCashier], direction="write"
                ),
                "receipt": convert_and_respect_annotation_metadata(
                    object_=receipt, annotation=CreateOperationReceipt, direction="write"
                ),
                "tags": tags,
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    async def get_transaction_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Operation]:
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
        AsyncHttpResponse[Operation]
            Transaction.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    async def create_voucher(
        self,
        *,
        receipt: CreateVoucherReceipt,
        nonce: typing.Optional[str] = OMIT,
        cashier: typing.Optional[CreateVoucherCashier] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VoucherInfo]:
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
        AsyncHttpResponse[VoucherInfo]
            Voucher.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "operations/voucher",
            method="POST",
            json={
                "nonce": nonce,
                "cashier": convert_and_respect_annotation_metadata(
                    object_=cashier, annotation=typing.Optional[CreateVoucherCashier], direction="write"
                ),
                "receipt": convert_and_respect_annotation_metadata(
                    object_=receipt, annotation=CreateVoucherReceipt, direction="write"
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
                _data = typing.cast(
                    VoucherInfo,
                    parse_obj_as(
                        type_=VoucherInfo,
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

    async def refund_transaction(
        self,
        id: int,
        *,
        partial_amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Operation]:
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
        AsyncHttpResponse[Operation]
            OK.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id)}/refund",
            method="POST",
            json={
                "partialAmount": partial_amount,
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    async def calculate_transaction_information(
        self,
        *,
        receipt: PurchaseCalcRequestReceipt,
        code: typing.Optional[str] = OMIT,
        participant: typing.Optional[PurchaseCalcRequestParticipant] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PurchaseCalcResponse]:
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
        AsyncHttpResponse[PurchaseCalcResponse]
            Payment information
        """
        _response = await self._client_wrapper.httpx_client.request(
            "operations/calc",
            method="POST",
            json={
                "code": code,
                "participant": convert_and_respect_annotation_metadata(
                    object_=participant, annotation=typing.Optional[PurchaseCalcRequestParticipant], direction="write"
                ),
                "receipt": convert_and_respect_annotation_metadata(
                    object_=receipt, annotation=PurchaseCalcRequestReceipt, direction="write"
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
                _data = typing.cast(
                    PurchaseCalcResponse,
                    parse_obj_as(
                        type_=PurchaseCalcResponse,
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

    async def rewarding_users_with_points_gift(
        self,
        *,
        points: float,
        participants: typing.Sequence[str],
        comment: typing.Optional[str] = OMIT,
        silent: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostOperationsRewardResponse]:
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
        AsyncHttpResponse[PostOperationsRewardResponse]
            Transaction information.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "operations/reward",
            method="POST",
            json={
                "points": points,
                "comment": comment,
                "participants": participants,
                "silent": silent,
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
                    PostOperationsRewardResponse,
                    parse_obj_as(
                        type_=PostOperationsRewardResponse,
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
