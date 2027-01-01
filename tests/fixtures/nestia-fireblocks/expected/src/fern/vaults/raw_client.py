

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.create_address_response import CreateAddressResponse
from ..types.create_vault_asset_response import CreateVaultAssetResponse
from ..types.paginated_asset_wallet_response import PaginatedAssetWalletResponse
from ..types.public_key_information import PublicKeyInformation
from ..types.unspent_inputs_response import UnspentInputsResponse
from ..types.vault_account import VaultAccount
from ..types.vault_accounts_paged_response import VaultAccountsPagedResponse
from ..types.vault_asset import VaultAsset
from ..types.vault_wallet_address import VaultWalletAddress
from .types.get_vault_accounts_paged_request_order_by import GetVaultAccountsPagedRequestOrderBy
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawVaultsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_vault_accounts(
        self,
        *,
        name_prefix: typing.Optional[str] = None,
        name_suffix: typing.Optional[str] = None,
        min_amount_threshold: typing.Optional[float] = None,
        asset_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[VaultAccount]]:
        """
        Gets all vault accounts in your workspace.

        Parameters
        ----------
        name_prefix : typing.Optional[str]

        name_suffix : typing.Optional[str]

        min_amount_threshold : typing.Optional[float]

        asset_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[VaultAccount]]
            A list of vault accounts
        """
        _response = self._client_wrapper.httpx_client.request(
            "vault/accounts",
            method="GET",
            params={
                "namePrefix": name_prefix,
                "nameSuffix": name_suffix,
                "minAmountThreshold": min_amount_threshold,
                "assetId": asset_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[VaultAccount],
                    parse_obj_as(
                        type_=typing.List[VaultAccount],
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

    def create_a_new_vault_account(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        hidden_on_ui: typing.Optional[bool] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        auto_fuel: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VaultAccount]:
        """
        Creates a new vault account with the requested name.

        Parameters
        ----------
        name : typing.Optional[str]
            Account Name

        hidden_on_ui : typing.Optional[bool]
            Optional - if true, the created account and all related transactions will not be shown on Fireblocks console

        customer_ref_id : typing.Optional[str]
            Optional - Sets a customer reference ID

        auto_fuel : typing.Optional[bool]
            Optional - Sets the autoFuel property of the vault account

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VaultAccount]
            A Vault Account object
        """
        _response = self._client_wrapper.httpx_client.request(
            "vault/accounts",
            method="POST",
            json={
                "name": name,
                "hiddenOnUI": hidden_on_ui,
                "customerRefId": customer_ref_id,
                "autoFuel": auto_fuel,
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
                    VaultAccount,
                    parse_obj_as(
                        type_=VaultAccount,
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

    def list_vault_acounts_paginated(
        self,
        *,
        name_prefix: typing.Optional[str] = None,
        name_suffix: typing.Optional[str] = None,
        min_amount_threshold: typing.Optional[float] = None,
        asset_id: typing.Optional[str] = None,
        order_by: typing.Optional[GetVaultAccountsPagedRequestOrderBy] = None,
        before: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VaultAccountsPagedResponse]:
        """
        Gets all vault accounts in your workspace. This endpoint returns a limited amount of results with a quick response time.

        Parameters
        ----------
        name_prefix : typing.Optional[str]

        name_suffix : typing.Optional[str]

        min_amount_threshold : typing.Optional[float]

        asset_id : typing.Optional[str]

        order_by : typing.Optional[GetVaultAccountsPagedRequestOrderBy]

        before : typing.Optional[str]

        after : typing.Optional[str]

        limit : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VaultAccountsPagedResponse]
            A VaultAccountsPagedResponse object
        """
        _response = self._client_wrapper.httpx_client.request(
            "vault/accounts_paged",
            method="GET",
            params={
                "namePrefix": name_prefix,
                "nameSuffix": name_suffix,
                "minAmountThreshold": min_amount_threshold,
                "assetId": asset_id,
                "orderBy": order_by,
                "before": before,
                "after": after,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VaultAccountsPagedResponse,
                    parse_obj_as(
                        type_=VaultAccountsPagedResponse,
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

    def find_a_vault_account_by_id(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VaultAccount]:
        """
        Returns the requested vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return type: string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VaultAccount]
            A Vault Account object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VaultAccount,
                    parse_obj_as(
                        type_=VaultAccount,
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

    def rename_a_vault_account(
        self,
        vault_account_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Renames the requested vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to edit

        name : typing.Optional[str]
            Account Name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}",
            method="PUT",
            json={
                "name": name,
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

    def list_asset_wallets_paginated(
        self,
        *,
        total_amount_larger_than: typing.Optional[float] = None,
        asset_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedAssetWalletResponse]:
        """
        Gets all asset wallets at all of the vault accounts in your workspace. An asset wallet is an asset at a vault account. This method allows fast traversal of all account balances.
        **Note:**
          - This API endpoint is in limited availability and available for selected customers. If you would like to get early access to this endpoint, please reach out to [Fireblocks Support](https://support.fireblocks.io/hc/en-us/requests/new?ticket_form_id=36000337220)
          - This API call is subject to [rate limits](https://developers.fireblocks.com/reference/rate-limiting).

        Parameters
        ----------
        total_amount_larger_than : typing.Optional[float]
            When specified, only asset wallets with total balance larger than this amount are returned.

        asset_id : typing.Optional[str]
            When specified, only asset wallets cross vault accounts that have this asset ID are returned.

        before : typing.Optional[str]
            Fetches the next paginated response before this element. This element is a cursor and is returned at the response of the previous page.

        after : typing.Optional[str]
            Fetches the next paginated response after this element. This element is a cursor and is returned at the response of the previous page.

        limit : typing.Optional[float]
            The maximum number of asset wallets in a single response. The default is 200 and the maximum is 1000.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedAssetWalletResponse]
            A PaginatedAssetWalletResponse object
        """
        _response = self._client_wrapper.httpx_client.request(
            "vault/asset_wallets",
            method="GET",
            params={
                "totalAmountLargerThan": total_amount_larger_than,
                "assetId": asset_id,
                "before": before,
                "after": after,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedAssetWalletResponse,
                    parse_obj_as(
                        type_=PaginatedAssetWalletResponse,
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

    def hide_a_vault_account_in_the_console(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Hides the requested vault account from the web console view.

        Parameters
        ----------
        vault_account_id : str
            The vault account to hide

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/hide",
            method="POST",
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

    def unhide_a_vault_account_in_the_console(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Makes a hidden vault account visible in web console view.

        Parameters
        ----------
        vault_account_id : str
            The vault account to unhide

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/unhide",
            method="POST",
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

    def activate_a_wallet_in_a_vault_account(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CreateVaultAssetResponse]:
        """
        Initiates activation for a wallet in a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return, or 'default' for the default vault account

        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateVaultAssetResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/activate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateVaultAssetResponse,
                    parse_obj_as(
                        type_=CreateVaultAssetResponse,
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

    def set_an_aml_kyt_customer_reference_id_for_a_vault_account(
        self,
        vault_account_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Assigns an AML/KYT customer reference ID for the vault account.

        Parameters
        ----------
        vault_account_id : str
            The vault account ID

        customer_ref_id : typing.Optional[str]
            Customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/set_customer_ref_id",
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

    def turn_autofueling_on_or_off(
        self,
        vault_account_id: str,
        *,
        auto_fuel: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Sets the autofueling property of the vault account to enabled or disabled.

        Parameters
        ----------
        vault_account_id : str
            The vault account ID

        auto_fuel : typing.Optional[bool]
            Auto Fuel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/set_auto_fuel",
            method="POST",
            json={
                "autoFuel": auto_fuel,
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

    def get_the_asset_balance_for_a_vault_account(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VaultAsset]:
        """
        Returns a wallet for a specific asset of a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return

        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VaultAsset]
            A VaultAsset object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VaultAsset,
                    parse_obj_as(
                        type_=VaultAsset,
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

    def create_a_new_wallet(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        eos_account_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateVaultAssetResponse]:
        """
        Creates a wallet for a specific asset in a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return, or 'default' for the default vault account

        asset_id : str
            The ID of the asset

        eos_account_name : typing.Optional[str]
            Optional - when creating an EOS wallet, the account name. If not provided, a random name will be generated

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateVaultAssetResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}",
            method="POST",
            json={
                "eosAccountName": eos_account_name,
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
                    CreateVaultAssetResponse,
                    parse_obj_as(
                        type_=CreateVaultAssetResponse,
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

    def refresh_asset_balance_data(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VaultAsset]:
        """
        Updates the balance of a specific asset in a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return

        asset_id : str
            The ID of the asset

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VaultAsset]
            A VaultAsset object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/balance",
            method="POST",
            json=request,
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VaultAsset,
                    parse_obj_as(
                        type_=VaultAsset,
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

    def get_asset_addresses(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[VaultWalletAddress]]:
        """
        Lists all addresses for specific asset of vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return

        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[VaultWalletAddress]]
            A list of deposit addresses
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/addresses",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[VaultWalletAddress],
                    parse_obj_as(
                        type_=typing.List[VaultWalletAddress],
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

    def create_new_asset_deposit_address(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        description: typing.Optional[str] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAddressResponse]:
        """
        Creates a new deposit address for an asset of a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return

        asset_id : str
            The ID of the asset

        description : typing.Optional[str]
            (Optional) Attach a description to the new address

        customer_ref_id : typing.Optional[str]
            Optional - Sets a customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateAddressResponse]
            The created address
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/addresses",
            method="POST",
            json={
                "description": description,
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
                    CreateAddressResponse,
                    parse_obj_as(
                        type_=CreateAddressResponse,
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

    def get_the_maximum_spendable_amount_in_a_single_transaction(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        manual_signging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Get the maximum amount of a particular asset that can be spent in a single transaction from a specified vault account (UTXO assets only, with a limitation on number of inputs embedded). Send several transactions if you want to spend more than the maximum spendable amount.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account, or 'default' for the default vault account

        asset_id : str
            The ID of the asset

        manual_signging : typing.Optional[bool]
            False by default. The maximum number of inputs depends if the transaction will be signed by an automated co-signer server or on a mobile device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/max_spendable_amount",
            method="GET",
            params={
                "manualSignging": manual_signging,
            },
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

    def update_address_description(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Updates the description of an existing address of an asset in a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account

        asset_id : str
            The ID of the asset

        address_id : str
            The address for which to add a description. For XRP, use <address>:<tag>, for all other assets, use only the address

        description : typing.Optional[str]
            The address description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/addresses/{encode_path_param(address_id)}",
            method="PUT",
            json={
                "description": description,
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

    def assign_aml_customer_reference_id(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Sets an AML/KYT customer reference ID for a specific address.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account

        asset_id : str
            The ID of the asset

        address_id : str
            The address for which to add a description. For XRP, use <address>:<tag>, for all other assets, use only the address

        customer_ref_id : typing.Optional[str]
            Customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/addresses/{encode_path_param(address_id)}/set_customer_ref_id",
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

    def convert_a_segwit_address_to_legacy_format(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateAddressResponse]:
        """
        Converts an existing segwit address to the legacy format.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account

        asset_id : str
            The ID of the asset

        address_id : str
            The segwit address to translate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateAddressResponse]
            The created address
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/addresses/{encode_path_param(address_id)}/create_legacy",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateAddressResponse,
                    parse_obj_as(
                        type_=CreateAddressResponse,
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

    def get_utxo_unspent_inputs_information(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[UnspentInputsResponse]]:
        """
        Returns unspent inputs information of an asset in a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account

        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[UnspentInputsResponse]]
            List of Unspent information per input
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/unspent_inputs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[UnspentInputsResponse],
                    parse_obj_as(
                        type_=typing.List[UnspentInputsResponse],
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

    def get_the_public_key_information(
        self,
        *,
        derivation_path: str,
        algorithm: str,
        compressed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicKeyInformation]:
        """
        Gets the public key information based on derivation path and signing algorithm.

        Parameters
        ----------
        derivation_path : str

        algorithm : str

        compressed : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PublicKeyInformation]
            Public key information
        """
        _response = self._client_wrapper.httpx_client.request(
            "vault/public_key_info/",
            method="GET",
            params={
                "derivationPath": derivation_path,
                "algorithm": algorithm,
                "compressed": compressed,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PublicKeyInformation,
                    parse_obj_as(
                        type_=PublicKeyInformation,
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

    def get_the_public_key_for_a_vault_account(
        self,
        vault_account_id: str,
        asset_id: str,
        change: float,
        address_index: float,
        *,
        compressed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicKeyInformation]:
        """
        Gets the public key information for the vault account.

        Parameters
        ----------
        vault_account_id : str

        asset_id : str

        change : float

        address_index : float

        compressed : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PublicKeyInformation]
            Public Key Information
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/{encode_path_param(change)}/{encode_path_param(address_index)}/public_key_info",
            method="GET",
            params={
                "compressed": compressed,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PublicKeyInformation,
                    parse_obj_as(
                        type_=PublicKeyInformation,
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

    def get_asset_balance_for_chosen_assets(
        self,
        *,
        account_name_prefix: typing.Optional[str] = None,
        account_name_suffix: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[VaultAsset]]:
        """
        Gets the assets amount summary for all accounts or filtered accounts.

        Parameters
        ----------
        account_name_prefix : typing.Optional[str]

        account_name_suffix : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[VaultAsset]]
            Amount by asset
        """
        _response = self._client_wrapper.httpx_client.request(
            "vault/assets",
            method="GET",
            params={
                "accountNamePrefix": account_name_prefix,
                "accountNameSuffix": account_name_suffix,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[VaultAsset],
                    parse_obj_as(
                        type_=typing.List[VaultAsset],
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

    def get_vault_balance_by_asset(
        self, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VaultAsset]:
        """
        Gets the vault balance summary for an asset.

        Parameters
        ----------
        asset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VaultAsset]
            Vault amount by asset
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vault/assets/{encode_path_param(asset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VaultAsset,
                    parse_obj_as(
                        type_=VaultAsset,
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


class AsyncRawVaultsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_vault_accounts(
        self,
        *,
        name_prefix: typing.Optional[str] = None,
        name_suffix: typing.Optional[str] = None,
        min_amount_threshold: typing.Optional[float] = None,
        asset_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[VaultAccount]]:
        """
        Gets all vault accounts in your workspace.

        Parameters
        ----------
        name_prefix : typing.Optional[str]

        name_suffix : typing.Optional[str]

        min_amount_threshold : typing.Optional[float]

        asset_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[VaultAccount]]
            A list of vault accounts
        """
        _response = await self._client_wrapper.httpx_client.request(
            "vault/accounts",
            method="GET",
            params={
                "namePrefix": name_prefix,
                "nameSuffix": name_suffix,
                "minAmountThreshold": min_amount_threshold,
                "assetId": asset_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[VaultAccount],
                    parse_obj_as(
                        type_=typing.List[VaultAccount],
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

    async def create_a_new_vault_account(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        hidden_on_ui: typing.Optional[bool] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        auto_fuel: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VaultAccount]:
        """
        Creates a new vault account with the requested name.

        Parameters
        ----------
        name : typing.Optional[str]
            Account Name

        hidden_on_ui : typing.Optional[bool]
            Optional - if true, the created account and all related transactions will not be shown on Fireblocks console

        customer_ref_id : typing.Optional[str]
            Optional - Sets a customer reference ID

        auto_fuel : typing.Optional[bool]
            Optional - Sets the autoFuel property of the vault account

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VaultAccount]
            A Vault Account object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "vault/accounts",
            method="POST",
            json={
                "name": name,
                "hiddenOnUI": hidden_on_ui,
                "customerRefId": customer_ref_id,
                "autoFuel": auto_fuel,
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
                    VaultAccount,
                    parse_obj_as(
                        type_=VaultAccount,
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

    async def list_vault_acounts_paginated(
        self,
        *,
        name_prefix: typing.Optional[str] = None,
        name_suffix: typing.Optional[str] = None,
        min_amount_threshold: typing.Optional[float] = None,
        asset_id: typing.Optional[str] = None,
        order_by: typing.Optional[GetVaultAccountsPagedRequestOrderBy] = None,
        before: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VaultAccountsPagedResponse]:
        """
        Gets all vault accounts in your workspace. This endpoint returns a limited amount of results with a quick response time.

        Parameters
        ----------
        name_prefix : typing.Optional[str]

        name_suffix : typing.Optional[str]

        min_amount_threshold : typing.Optional[float]

        asset_id : typing.Optional[str]

        order_by : typing.Optional[GetVaultAccountsPagedRequestOrderBy]

        before : typing.Optional[str]

        after : typing.Optional[str]

        limit : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VaultAccountsPagedResponse]
            A VaultAccountsPagedResponse object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "vault/accounts_paged",
            method="GET",
            params={
                "namePrefix": name_prefix,
                "nameSuffix": name_suffix,
                "minAmountThreshold": min_amount_threshold,
                "assetId": asset_id,
                "orderBy": order_by,
                "before": before,
                "after": after,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VaultAccountsPagedResponse,
                    parse_obj_as(
                        type_=VaultAccountsPagedResponse,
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

    async def find_a_vault_account_by_id(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VaultAccount]:
        """
        Returns the requested vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return type: string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VaultAccount]
            A Vault Account object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VaultAccount,
                    parse_obj_as(
                        type_=VaultAccount,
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

    async def rename_a_vault_account(
        self,
        vault_account_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Renames the requested vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to edit

        name : typing.Optional[str]
            Account Name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}",
            method="PUT",
            json={
                "name": name,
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

    async def list_asset_wallets_paginated(
        self,
        *,
        total_amount_larger_than: typing.Optional[float] = None,
        asset_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedAssetWalletResponse]:
        """
        Gets all asset wallets at all of the vault accounts in your workspace. An asset wallet is an asset at a vault account. This method allows fast traversal of all account balances.
        **Note:**
          - This API endpoint is in limited availability and available for selected customers. If you would like to get early access to this endpoint, please reach out to [Fireblocks Support](https://support.fireblocks.io/hc/en-us/requests/new?ticket_form_id=36000337220)
          - This API call is subject to [rate limits](https://developers.fireblocks.com/reference/rate-limiting).

        Parameters
        ----------
        total_amount_larger_than : typing.Optional[float]
            When specified, only asset wallets with total balance larger than this amount are returned.

        asset_id : typing.Optional[str]
            When specified, only asset wallets cross vault accounts that have this asset ID are returned.

        before : typing.Optional[str]
            Fetches the next paginated response before this element. This element is a cursor and is returned at the response of the previous page.

        after : typing.Optional[str]
            Fetches the next paginated response after this element. This element is a cursor and is returned at the response of the previous page.

        limit : typing.Optional[float]
            The maximum number of asset wallets in a single response. The default is 200 and the maximum is 1000.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedAssetWalletResponse]
            A PaginatedAssetWalletResponse object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "vault/asset_wallets",
            method="GET",
            params={
                "totalAmountLargerThan": total_amount_larger_than,
                "assetId": asset_id,
                "before": before,
                "after": after,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedAssetWalletResponse,
                    parse_obj_as(
                        type_=PaginatedAssetWalletResponse,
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

    async def hide_a_vault_account_in_the_console(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Hides the requested vault account from the web console view.

        Parameters
        ----------
        vault_account_id : str
            The vault account to hide

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/hide",
            method="POST",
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

    async def unhide_a_vault_account_in_the_console(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Makes a hidden vault account visible in web console view.

        Parameters
        ----------
        vault_account_id : str
            The vault account to unhide

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/unhide",
            method="POST",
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

    async def activate_a_wallet_in_a_vault_account(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CreateVaultAssetResponse]:
        """
        Initiates activation for a wallet in a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return, or 'default' for the default vault account

        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateVaultAssetResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/activate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateVaultAssetResponse,
                    parse_obj_as(
                        type_=CreateVaultAssetResponse,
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

    async def set_an_aml_kyt_customer_reference_id_for_a_vault_account(
        self,
        vault_account_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Assigns an AML/KYT customer reference ID for the vault account.

        Parameters
        ----------
        vault_account_id : str
            The vault account ID

        customer_ref_id : typing.Optional[str]
            Customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/set_customer_ref_id",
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

    async def turn_autofueling_on_or_off(
        self,
        vault_account_id: str,
        *,
        auto_fuel: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Sets the autofueling property of the vault account to enabled or disabled.

        Parameters
        ----------
        vault_account_id : str
            The vault account ID

        auto_fuel : typing.Optional[bool]
            Auto Fuel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/set_auto_fuel",
            method="POST",
            json={
                "autoFuel": auto_fuel,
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

    async def get_the_asset_balance_for_a_vault_account(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VaultAsset]:
        """
        Returns a wallet for a specific asset of a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return

        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VaultAsset]
            A VaultAsset object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VaultAsset,
                    parse_obj_as(
                        type_=VaultAsset,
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

    async def create_a_new_wallet(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        eos_account_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateVaultAssetResponse]:
        """
        Creates a wallet for a specific asset in a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return, or 'default' for the default vault account

        asset_id : str
            The ID of the asset

        eos_account_name : typing.Optional[str]
            Optional - when creating an EOS wallet, the account name. If not provided, a random name will be generated

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateVaultAssetResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}",
            method="POST",
            json={
                "eosAccountName": eos_account_name,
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
                    CreateVaultAssetResponse,
                    parse_obj_as(
                        type_=CreateVaultAssetResponse,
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

    async def refresh_asset_balance_data(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VaultAsset]:
        """
        Updates the balance of a specific asset in a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return

        asset_id : str
            The ID of the asset

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VaultAsset]
            A VaultAsset object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/balance",
            method="POST",
            json=request,
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VaultAsset,
                    parse_obj_as(
                        type_=VaultAsset,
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

    async def get_asset_addresses(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[VaultWalletAddress]]:
        """
        Lists all addresses for specific asset of vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return

        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[VaultWalletAddress]]
            A list of deposit addresses
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/addresses",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[VaultWalletAddress],
                    parse_obj_as(
                        type_=typing.List[VaultWalletAddress],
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

    async def create_new_asset_deposit_address(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        description: typing.Optional[str] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateAddressResponse]:
        """
        Creates a new deposit address for an asset of a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account to return

        asset_id : str
            The ID of the asset

        description : typing.Optional[str]
            (Optional) Attach a description to the new address

        customer_ref_id : typing.Optional[str]
            Optional - Sets a customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateAddressResponse]
            The created address
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/addresses",
            method="POST",
            json={
                "description": description,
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
                    CreateAddressResponse,
                    parse_obj_as(
                        type_=CreateAddressResponse,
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

    async def get_the_maximum_spendable_amount_in_a_single_transaction(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        manual_signging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Get the maximum amount of a particular asset that can be spent in a single transaction from a specified vault account (UTXO assets only, with a limitation on number of inputs embedded). Send several transactions if you want to spend more than the maximum spendable amount.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account, or 'default' for the default vault account

        asset_id : str
            The ID of the asset

        manual_signging : typing.Optional[bool]
            False by default. The maximum number of inputs depends if the transaction will be signed by an automated co-signer server or on a mobile device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/max_spendable_amount",
            method="GET",
            params={
                "manualSignging": manual_signging,
            },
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

    async def update_address_description(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Updates the description of an existing address of an asset in a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account

        asset_id : str
            The ID of the asset

        address_id : str
            The address for which to add a description. For XRP, use <address>:<tag>, for all other assets, use only the address

        description : typing.Optional[str]
            The address description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/addresses/{encode_path_param(address_id)}",
            method="PUT",
            json={
                "description": description,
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

    async def assign_aml_customer_reference_id(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Sets an AML/KYT customer reference ID for a specific address.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account

        asset_id : str
            The ID of the asset

        address_id : str
            The address for which to add a description. For XRP, use <address>:<tag>, for all other assets, use only the address

        customer_ref_id : typing.Optional[str]
            Customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/addresses/{encode_path_param(address_id)}/set_customer_ref_id",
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

    async def convert_a_segwit_address_to_legacy_format(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateAddressResponse]:
        """
        Converts an existing segwit address to the legacy format.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account

        asset_id : str
            The ID of the asset

        address_id : str
            The segwit address to translate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateAddressResponse]
            The created address
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/addresses/{encode_path_param(address_id)}/create_legacy",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateAddressResponse,
                    parse_obj_as(
                        type_=CreateAddressResponse,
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

    async def get_utxo_unspent_inputs_information(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[UnspentInputsResponse]]:
        """
        Returns unspent inputs information of an asset in a vault account.

        Parameters
        ----------
        vault_account_id : str
            The ID of the vault account

        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[UnspentInputsResponse]]
            List of Unspent information per input
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/unspent_inputs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[UnspentInputsResponse],
                    parse_obj_as(
                        type_=typing.List[UnspentInputsResponse],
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

    async def get_the_public_key_information(
        self,
        *,
        derivation_path: str,
        algorithm: str,
        compressed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PublicKeyInformation]:
        """
        Gets the public key information based on derivation path and signing algorithm.

        Parameters
        ----------
        derivation_path : str

        algorithm : str

        compressed : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PublicKeyInformation]
            Public key information
        """
        _response = await self._client_wrapper.httpx_client.request(
            "vault/public_key_info/",
            method="GET",
            params={
                "derivationPath": derivation_path,
                "algorithm": algorithm,
                "compressed": compressed,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PublicKeyInformation,
                    parse_obj_as(
                        type_=PublicKeyInformation,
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

    async def get_the_public_key_for_a_vault_account(
        self,
        vault_account_id: str,
        asset_id: str,
        change: float,
        address_index: float,
        *,
        compressed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PublicKeyInformation]:
        """
        Gets the public key information for the vault account.

        Parameters
        ----------
        vault_account_id : str

        asset_id : str

        change : float

        address_index : float

        compressed : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PublicKeyInformation]
            Public Key Information
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/accounts/{encode_path_param(vault_account_id)}/{encode_path_param(asset_id)}/{encode_path_param(change)}/{encode_path_param(address_index)}/public_key_info",
            method="GET",
            params={
                "compressed": compressed,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PublicKeyInformation,
                    parse_obj_as(
                        type_=PublicKeyInformation,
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

    async def get_asset_balance_for_chosen_assets(
        self,
        *,
        account_name_prefix: typing.Optional[str] = None,
        account_name_suffix: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[VaultAsset]]:
        """
        Gets the assets amount summary for all accounts or filtered accounts.

        Parameters
        ----------
        account_name_prefix : typing.Optional[str]

        account_name_suffix : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[VaultAsset]]
            Amount by asset
        """
        _response = await self._client_wrapper.httpx_client.request(
            "vault/assets",
            method="GET",
            params={
                "accountNamePrefix": account_name_prefix,
                "accountNameSuffix": account_name_suffix,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[VaultAsset],
                    parse_obj_as(
                        type_=typing.List[VaultAsset],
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

    async def get_vault_balance_by_asset(
        self, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VaultAsset]:
        """
        Gets the vault balance summary for an asset.

        Parameters
        ----------
        asset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VaultAsset]
            Vault amount by asset
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vault/assets/{encode_path_param(asset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VaultAsset,
                    parse_obj_as(
                        type_=VaultAsset,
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
