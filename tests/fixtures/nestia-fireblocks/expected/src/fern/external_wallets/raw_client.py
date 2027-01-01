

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
from ..types.external_wallet_asset import ExternalWalletAsset
from ..types.unmanaged_wallet import UnmanagedWallet
from .types.post_external_wallets_wallet_id_asset_id_request_body import PostExternalWalletsWalletIdAssetIdRequestBody
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawExternalWalletsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_external_wallets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[UnmanagedWallet]]:
        """
        Gets a list of external wallets under the workspace.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[UnmanagedWallet]]
            A list of external wallets
        """
        _response = self._client_wrapper.httpx_client.request(
            "external_wallets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[UnmanagedWallet],
                    parse_obj_as(
                        type_=typing.List[UnmanagedWallet],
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

    def create_an_external_wallet(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UnmanagedWallet]:
        """
        Creates a new external wallet with the requested name.

        Parameters
        ----------
        name : typing.Optional[str]
            the wallet's display name

        customer_ref_id : typing.Optional[str]
            Optional - Sets a customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UnmanagedWallet]
            A Wallet object
        """
        _response = self._client_wrapper.httpx_client.request(
            "external_wallets",
            method="POST",
            json={
                "name": name,
                "customerRefId": customer_ref_id,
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
                    UnmanagedWallet,
                    parse_obj_as(
                        type_=UnmanagedWallet,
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

    def find_an_external_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UnmanagedWallet]:
        """
        Returns an external wallet by ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UnmanagedWallet]
            A Wallet object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UnmanagedWallet,
                    parse_obj_as(
                        type_=UnmanagedWallet,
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

    def delete_an_external_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes an external wallet by ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}",
            method="DELETE",
            request_options=request_options,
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

    def set_an_aml_customer_reference_id_for_an_external_wallet(
        self,
        wallet_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Sets an AML/KYT customer reference ID for the specific external wallet.

        Parameters
        ----------
        wallet_id : str
            The wallet ID

        customer_ref_id : typing.Optional[str]
            Customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}/set_customer_ref_id",
            method="POST",
            json={
                "customerRefId": customer_ref_id,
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

    def get_an_asset_from_an_external_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ExternalWalletAsset]:
        """
        Returns an external wallet by wallet ID and asset ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExternalWalletAsset]
            A Wallet Asset object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}/{encode_path_param(asset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExternalWalletAsset,
                    parse_obj_as(
                        type_=ExternalWalletAsset,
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

    def add_an_asset_to_an_external_wallet(
        self,
        wallet_id: str,
        asset_id: str,
        *,
        request: PostExternalWalletsWalletIdAssetIdRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExternalWalletAsset]:
        """
        Adds an asset to an existing external wallet.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to add

        request : PostExternalWalletsWalletIdAssetIdRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExternalWalletAsset]
            A Wallet Asset object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}/{encode_path_param(asset_id)}",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=PostExternalWalletsWalletIdAssetIdRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExternalWalletAsset,
                    parse_obj_as(
                        type_=ExternalWalletAsset,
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

    def delete_an_asset_from_an_external_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes an external wallet asset by ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}/{encode_path_param(asset_id)}",
            method="DELETE",
            request_options=request_options,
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


class AsyncRawExternalWalletsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_external_wallets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[UnmanagedWallet]]:
        """
        Gets a list of external wallets under the workspace.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[UnmanagedWallet]]
            A list of external wallets
        """
        _response = await self._client_wrapper.httpx_client.request(
            "external_wallets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[UnmanagedWallet],
                    parse_obj_as(
                        type_=typing.List[UnmanagedWallet],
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

    async def create_an_external_wallet(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UnmanagedWallet]:
        """
        Creates a new external wallet with the requested name.

        Parameters
        ----------
        name : typing.Optional[str]
            the wallet's display name

        customer_ref_id : typing.Optional[str]
            Optional - Sets a customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UnmanagedWallet]
            A Wallet object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "external_wallets",
            method="POST",
            json={
                "name": name,
                "customerRefId": customer_ref_id,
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
                    UnmanagedWallet,
                    parse_obj_as(
                        type_=UnmanagedWallet,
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

    async def find_an_external_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UnmanagedWallet]:
        """
        Returns an external wallet by ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UnmanagedWallet]
            A Wallet object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UnmanagedWallet,
                    parse_obj_as(
                        type_=UnmanagedWallet,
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

    async def delete_an_external_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes an external wallet by ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}",
            method="DELETE",
            request_options=request_options,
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

    async def set_an_aml_customer_reference_id_for_an_external_wallet(
        self,
        wallet_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Sets an AML/KYT customer reference ID for the specific external wallet.

        Parameters
        ----------
        wallet_id : str
            The wallet ID

        customer_ref_id : typing.Optional[str]
            Customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}/set_customer_ref_id",
            method="POST",
            json={
                "customerRefId": customer_ref_id,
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

    async def get_an_asset_from_an_external_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ExternalWalletAsset]:
        """
        Returns an external wallet by wallet ID and asset ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExternalWalletAsset]
            A Wallet Asset object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}/{encode_path_param(asset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExternalWalletAsset,
                    parse_obj_as(
                        type_=ExternalWalletAsset,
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

    async def add_an_asset_to_an_external_wallet(
        self,
        wallet_id: str,
        asset_id: str,
        *,
        request: PostExternalWalletsWalletIdAssetIdRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExternalWalletAsset]:
        """
        Adds an asset to an existing external wallet.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to add

        request : PostExternalWalletsWalletIdAssetIdRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExternalWalletAsset]
            A Wallet Asset object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}/{encode_path_param(asset_id)}",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=PostExternalWalletsWalletIdAssetIdRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExternalWalletAsset,
                    parse_obj_as(
                        type_=ExternalWalletAsset,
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

    async def delete_an_asset_from_an_external_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes an external wallet asset by ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"external_wallets/{encode_path_param(wallet_id)}/{encode_path_param(asset_id)}",
            method="DELETE",
            request_options=request_options,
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
