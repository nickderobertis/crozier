

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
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
from .raw_client import AsyncRawVaultsClient, RawVaultsClient
from .types.get_vault_accounts_paged_request_order_by import GetVaultAccountsPagedRequestOrderBy


OMIT = typing.cast(typing.Any, ...)


class VaultsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVaultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVaultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVaultsClient
        """
        return self._raw_client

    def list_vault_accounts(
        self,
        *,
        name_prefix: typing.Optional[str] = None,
        name_suffix: typing.Optional[str] = None,
        min_amount_threshold: typing.Optional[float] = None,
        asset_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[VaultAccount]:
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
        typing.List[VaultAccount]
            A list of vault accounts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.list_vault_accounts()
        """
        _response = self._raw_client.list_vault_accounts(
            name_prefix=name_prefix,
            name_suffix=name_suffix,
            min_amount_threshold=min_amount_threshold,
            asset_id=asset_id,
            request_options=request_options,
        )
        return _response.data

    def create_a_new_vault_account(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        hidden_on_ui: typing.Optional[bool] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        auto_fuel: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VaultAccount:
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
        VaultAccount
            A Vault Account object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.create_a_new_vault_account()
        """
        _response = self._raw_client.create_a_new_vault_account(
            name=name,
            hidden_on_ui=hidden_on_ui,
            customer_ref_id=customer_ref_id,
            auto_fuel=auto_fuel,
            request_options=request_options,
        )
        return _response.data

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
    ) -> VaultAccountsPagedResponse:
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
        VaultAccountsPagedResponse
            A VaultAccountsPagedResponse object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.list_vault_acounts_paginated()
        """
        _response = self._raw_client.list_vault_acounts_paginated(
            name_prefix=name_prefix,
            name_suffix=name_suffix,
            min_amount_threshold=min_amount_threshold,
            asset_id=asset_id,
            order_by=order_by,
            before=before,
            after=after,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def find_a_vault_account_by_id(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VaultAccount:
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
        VaultAccount
            A Vault Account object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.find_a_vault_account_by_id(
            vault_account_id="vaultAccountId",
        )
        """
        _response = self._raw_client.find_a_vault_account_by_id(vault_account_id, request_options=request_options)
        return _response.data

    def rename_a_vault_account(
        self,
        vault_account_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.rename_a_vault_account(
            vault_account_id="vaultAccountId",
        )
        """
        _response = self._raw_client.rename_a_vault_account(
            vault_account_id, name=name, request_options=request_options
        )
        return _response.data

    def list_asset_wallets_paginated(
        self,
        *,
        total_amount_larger_than: typing.Optional[float] = None,
        asset_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAssetWalletResponse:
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
        PaginatedAssetWalletResponse
            A PaginatedAssetWalletResponse object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.list_asset_wallets_paginated()
        """
        _response = self._raw_client.list_asset_wallets_paginated(
            total_amount_larger_than=total_amount_larger_than,
            asset_id=asset_id,
            before=before,
            after=after,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def hide_a_vault_account_in_the_console(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.hide_a_vault_account_in_the_console(
            vault_account_id="vaultAccountId",
        )
        """
        _response = self._raw_client.hide_a_vault_account_in_the_console(
            vault_account_id, request_options=request_options
        )
        return _response.data

    def unhide_a_vault_account_in_the_console(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.unhide_a_vault_account_in_the_console(
            vault_account_id="vaultAccountId",
        )
        """
        _response = self._raw_client.unhide_a_vault_account_in_the_console(
            vault_account_id, request_options=request_options
        )
        return _response.data

    def activate_a_wallet_in_a_vault_account(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateVaultAssetResponse:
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
        CreateVaultAssetResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.activate_a_wallet_in_a_vault_account(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.activate_a_wallet_in_a_vault_account(
            vault_account_id, asset_id, request_options=request_options
        )
        return _response.data

    def set_an_aml_kyt_customer_reference_id_for_a_vault_account(
        self,
        vault_account_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.set_an_aml_kyt_customer_reference_id_for_a_vault_account(
            vault_account_id="vaultAccountId",
        )
        """
        _response = self._raw_client.set_an_aml_kyt_customer_reference_id_for_a_vault_account(
            vault_account_id, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    def turn_autofueling_on_or_off(
        self,
        vault_account_id: str,
        *,
        auto_fuel: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.turn_autofueling_on_or_off(
            vault_account_id="vaultAccountId",
        )
        """
        _response = self._raw_client.turn_autofueling_on_or_off(
            vault_account_id, auto_fuel=auto_fuel, request_options=request_options
        )
        return _response.data

    def get_the_asset_balance_for_a_vault_account(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VaultAsset:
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
        VaultAsset
            A VaultAsset object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.get_the_asset_balance_for_a_vault_account(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.get_the_asset_balance_for_a_vault_account(
            vault_account_id, asset_id, request_options=request_options
        )
        return _response.data

    def create_a_new_wallet(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        eos_account_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateVaultAssetResponse:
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
        CreateVaultAssetResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.create_a_new_wallet(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.create_a_new_wallet(
            vault_account_id, asset_id, eos_account_name=eos_account_name, request_options=request_options
        )
        return _response.data

    def refresh_asset_balance_data(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VaultAsset:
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
        VaultAsset
            A VaultAsset object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.refresh_asset_balance_data(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.refresh_asset_balance_data(
            vault_account_id, asset_id, request=request, request_options=request_options
        )
        return _response.data

    def get_asset_addresses(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[VaultWalletAddress]:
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
        typing.List[VaultWalletAddress]
            A list of deposit addresses

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.get_asset_addresses(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.get_asset_addresses(vault_account_id, asset_id, request_options=request_options)
        return _response.data

    def create_new_asset_deposit_address(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        description: typing.Optional[str] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateAddressResponse:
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
        CreateAddressResponse
            The created address

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.create_new_asset_deposit_address(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.create_new_asset_deposit_address(
            vault_account_id,
            asset_id,
            description=description,
            customer_ref_id=customer_ref_id,
            request_options=request_options,
        )
        return _response.data

    def get_the_maximum_spendable_amount_in_a_single_transaction(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        manual_signging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.get_the_maximum_spendable_amount_in_a_single_transaction(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.get_the_maximum_spendable_amount_in_a_single_transaction(
            vault_account_id, asset_id, manual_signging=manual_signging, request_options=request_options
        )
        return _response.data

    def update_address_description(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.update_address_description(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
            address_id="addressId",
        )
        """
        _response = self._raw_client.update_address_description(
            vault_account_id, asset_id, address_id, description=description, request_options=request_options
        )
        return _response.data

    def assign_aml_customer_reference_id(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.assign_aml_customer_reference_id(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
            address_id="addressId",
        )
        """
        _response = self._raw_client.assign_aml_customer_reference_id(
            vault_account_id, asset_id, address_id, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    def convert_a_segwit_address_to_legacy_format(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateAddressResponse:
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
        CreateAddressResponse
            The created address

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.convert_a_segwit_address_to_legacy_format(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
            address_id="addressId",
        )
        """
        _response = self._raw_client.convert_a_segwit_address_to_legacy_format(
            vault_account_id, asset_id, address_id, request_options=request_options
        )
        return _response.data

    def get_utxo_unspent_inputs_information(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UnspentInputsResponse]:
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
        typing.List[UnspentInputsResponse]
            List of Unspent information per input

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.get_utxo_unspent_inputs_information(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.get_utxo_unspent_inputs_information(
            vault_account_id, asset_id, request_options=request_options
        )
        return _response.data

    def get_the_public_key_information(
        self,
        *,
        derivation_path: str,
        algorithm: str,
        compressed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublicKeyInformation:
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
        PublicKeyInformation
            Public key information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.get_the_public_key_information(
            derivation_path="derivationPath",
            algorithm="algorithm",
        )
        """
        _response = self._raw_client.get_the_public_key_information(
            derivation_path=derivation_path, algorithm=algorithm, compressed=compressed, request_options=request_options
        )
        return _response.data

    def get_the_public_key_for_a_vault_account(
        self,
        vault_account_id: str,
        asset_id: str,
        change: float,
        address_index: float,
        *,
        compressed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublicKeyInformation:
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
        PublicKeyInformation
            Public Key Information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.get_the_public_key_for_a_vault_account(
            vault_account_id="vaultAccountId",
            asset_id="assetId",
            change=1.1,
            address_index=1.1,
        )
        """
        _response = self._raw_client.get_the_public_key_for_a_vault_account(
            vault_account_id, asset_id, change, address_index, compressed=compressed, request_options=request_options
        )
        return _response.data

    def get_asset_balance_for_chosen_assets(
        self,
        *,
        account_name_prefix: typing.Optional[str] = None,
        account_name_suffix: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[VaultAsset]:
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
        typing.List[VaultAsset]
            Amount by asset

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.get_asset_balance_for_chosen_assets()
        """
        _response = self._raw_client.get_asset_balance_for_chosen_assets(
            account_name_prefix=account_name_prefix,
            account_name_suffix=account_name_suffix,
            request_options=request_options,
        )
        return _response.data

    def get_vault_balance_by_asset(
        self, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VaultAsset:
        """
        Gets the vault balance summary for an asset.

        Parameters
        ----------
        asset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VaultAsset
            Vault amount by asset

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.vaults.get_vault_balance_by_asset(
            asset_id="assetId",
        )
        """
        _response = self._raw_client.get_vault_balance_by_asset(asset_id, request_options=request_options)
        return _response.data


class AsyncVaultsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVaultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVaultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVaultsClient
        """
        return self._raw_client

    async def list_vault_accounts(
        self,
        *,
        name_prefix: typing.Optional[str] = None,
        name_suffix: typing.Optional[str] = None,
        min_amount_threshold: typing.Optional[float] = None,
        asset_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[VaultAccount]:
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
        typing.List[VaultAccount]
            A list of vault accounts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.list_vault_accounts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_vault_accounts(
            name_prefix=name_prefix,
            name_suffix=name_suffix,
            min_amount_threshold=min_amount_threshold,
            asset_id=asset_id,
            request_options=request_options,
        )
        return _response.data

    async def create_a_new_vault_account(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        hidden_on_ui: typing.Optional[bool] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        auto_fuel: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VaultAccount:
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
        VaultAccount
            A Vault Account object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.create_a_new_vault_account()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_vault_account(
            name=name,
            hidden_on_ui=hidden_on_ui,
            customer_ref_id=customer_ref_id,
            auto_fuel=auto_fuel,
            request_options=request_options,
        )
        return _response.data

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
    ) -> VaultAccountsPagedResponse:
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
        VaultAccountsPagedResponse
            A VaultAccountsPagedResponse object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.list_vault_acounts_paginated()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_vault_acounts_paginated(
            name_prefix=name_prefix,
            name_suffix=name_suffix,
            min_amount_threshold=min_amount_threshold,
            asset_id=asset_id,
            order_by=order_by,
            before=before,
            after=after,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def find_a_vault_account_by_id(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VaultAccount:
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
        VaultAccount
            A Vault Account object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.find_a_vault_account_by_id(
                vault_account_id="vaultAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_a_vault_account_by_id(vault_account_id, request_options=request_options)
        return _response.data

    async def rename_a_vault_account(
        self,
        vault_account_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.rename_a_vault_account(
                vault_account_id="vaultAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rename_a_vault_account(
            vault_account_id, name=name, request_options=request_options
        )
        return _response.data

    async def list_asset_wallets_paginated(
        self,
        *,
        total_amount_larger_than: typing.Optional[float] = None,
        asset_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAssetWalletResponse:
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
        PaginatedAssetWalletResponse
            A PaginatedAssetWalletResponse object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.list_asset_wallets_paginated()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_asset_wallets_paginated(
            total_amount_larger_than=total_amount_larger_than,
            asset_id=asset_id,
            before=before,
            after=after,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def hide_a_vault_account_in_the_console(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.hide_a_vault_account_in_the_console(
                vault_account_id="vaultAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.hide_a_vault_account_in_the_console(
            vault_account_id, request_options=request_options
        )
        return _response.data

    async def unhide_a_vault_account_in_the_console(
        self, vault_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.unhide_a_vault_account_in_the_console(
                vault_account_id="vaultAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unhide_a_vault_account_in_the_console(
            vault_account_id, request_options=request_options
        )
        return _response.data

    async def activate_a_wallet_in_a_vault_account(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateVaultAssetResponse:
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
        CreateVaultAssetResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.activate_a_wallet_in_a_vault_account(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.activate_a_wallet_in_a_vault_account(
            vault_account_id, asset_id, request_options=request_options
        )
        return _response.data

    async def set_an_aml_kyt_customer_reference_id_for_a_vault_account(
        self,
        vault_account_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.set_an_aml_kyt_customer_reference_id_for_a_vault_account(
                vault_account_id="vaultAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_an_aml_kyt_customer_reference_id_for_a_vault_account(
            vault_account_id, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    async def turn_autofueling_on_or_off(
        self,
        vault_account_id: str,
        *,
        auto_fuel: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.turn_autofueling_on_or_off(
                vault_account_id="vaultAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.turn_autofueling_on_or_off(
            vault_account_id, auto_fuel=auto_fuel, request_options=request_options
        )
        return _response.data

    async def get_the_asset_balance_for_a_vault_account(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VaultAsset:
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
        VaultAsset
            A VaultAsset object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.get_the_asset_balance_for_a_vault_account(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_the_asset_balance_for_a_vault_account(
            vault_account_id, asset_id, request_options=request_options
        )
        return _response.data

    async def create_a_new_wallet(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        eos_account_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateVaultAssetResponse:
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
        CreateVaultAssetResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.create_a_new_wallet(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_wallet(
            vault_account_id, asset_id, eos_account_name=eos_account_name, request_options=request_options
        )
        return _response.data

    async def refresh_asset_balance_data(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VaultAsset:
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
        VaultAsset
            A VaultAsset object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.refresh_asset_balance_data(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh_asset_balance_data(
            vault_account_id, asset_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_asset_addresses(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[VaultWalletAddress]:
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
        typing.List[VaultWalletAddress]
            A list of deposit addresses

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.get_asset_addresses(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_addresses(
            vault_account_id, asset_id, request_options=request_options
        )
        return _response.data

    async def create_new_asset_deposit_address(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        description: typing.Optional[str] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateAddressResponse:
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
        CreateAddressResponse
            The created address

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.create_new_asset_deposit_address(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_new_asset_deposit_address(
            vault_account_id,
            asset_id,
            description=description,
            customer_ref_id=customer_ref_id,
            request_options=request_options,
        )
        return _response.data

    async def get_the_maximum_spendable_amount_in_a_single_transaction(
        self,
        vault_account_id: str,
        asset_id: str,
        *,
        manual_signging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.get_the_maximum_spendable_amount_in_a_single_transaction(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_the_maximum_spendable_amount_in_a_single_transaction(
            vault_account_id, asset_id, manual_signging=manual_signging, request_options=request_options
        )
        return _response.data

    async def update_address_description(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.update_address_description(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
                address_id="addressId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_address_description(
            vault_account_id, asset_id, address_id, description=description, request_options=request_options
        )
        return _response.data

    async def assign_aml_customer_reference_id(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.assign_aml_customer_reference_id(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
                address_id="addressId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.assign_aml_customer_reference_id(
            vault_account_id, asset_id, address_id, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    async def convert_a_segwit_address_to_legacy_format(
        self,
        vault_account_id: str,
        asset_id: str,
        address_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateAddressResponse:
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
        CreateAddressResponse
            The created address

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.convert_a_segwit_address_to_legacy_format(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
                address_id="addressId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.convert_a_segwit_address_to_legacy_format(
            vault_account_id, asset_id, address_id, request_options=request_options
        )
        return _response.data

    async def get_utxo_unspent_inputs_information(
        self, vault_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UnspentInputsResponse]:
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
        typing.List[UnspentInputsResponse]
            List of Unspent information per input

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.get_utxo_unspent_inputs_information(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_utxo_unspent_inputs_information(
            vault_account_id, asset_id, request_options=request_options
        )
        return _response.data

    async def get_the_public_key_information(
        self,
        *,
        derivation_path: str,
        algorithm: str,
        compressed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublicKeyInformation:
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
        PublicKeyInformation
            Public key information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.get_the_public_key_information(
                derivation_path="derivationPath",
                algorithm="algorithm",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_the_public_key_information(
            derivation_path=derivation_path, algorithm=algorithm, compressed=compressed, request_options=request_options
        )
        return _response.data

    async def get_the_public_key_for_a_vault_account(
        self,
        vault_account_id: str,
        asset_id: str,
        change: float,
        address_index: float,
        *,
        compressed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublicKeyInformation:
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
        PublicKeyInformation
            Public Key Information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.get_the_public_key_for_a_vault_account(
                vault_account_id="vaultAccountId",
                asset_id="assetId",
                change=1.1,
                address_index=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_the_public_key_for_a_vault_account(
            vault_account_id, asset_id, change, address_index, compressed=compressed, request_options=request_options
        )
        return _response.data

    async def get_asset_balance_for_chosen_assets(
        self,
        *,
        account_name_prefix: typing.Optional[str] = None,
        account_name_suffix: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[VaultAsset]:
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
        typing.List[VaultAsset]
            Amount by asset

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.get_asset_balance_for_chosen_assets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_balance_for_chosen_assets(
            account_name_prefix=account_name_prefix,
            account_name_suffix=account_name_suffix,
            request_options=request_options,
        )
        return _response.data

    async def get_vault_balance_by_asset(
        self, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VaultAsset:
        """
        Gets the vault balance summary for an asset.

        Parameters
        ----------
        asset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VaultAsset
            Vault amount by asset

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.vaults.get_vault_balance_by_asset(
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vault_balance_by_asset(asset_id, request_options=request_options)
        return _response.data
