# Reference
## Vaults
<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L38-L85">list_vault_accounts</a>(...) -> typing.List[VaultAccount]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets all vault accounts in your workspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.list_vault_accounts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name_suffix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**min_amount_threshold:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L87-L138">create_a_new_vault_account</a>(...) -> VaultAccount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new vault account with the requested name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.create_a_new_vault_account()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — Account Name
    
</dd>
</dl>

<dl>
<dd>

**hidden_on_ui:** `typing.Optional[bool]` — Optional - if true, the created account and all related transactions will not be shown on Fireblocks console
    
</dd>
</dl>

<dl>
<dd>

**customer_ref_id:** `typing.Optional[str]` — Optional - Sets a customer reference ID
    
</dd>
</dl>

<dl>
<dd>

**auto_fuel:** `typing.Optional[bool]` — Optional - Sets the autoFuel property of the vault account
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L140-L203">list_vault_acounts_paginated</a>(...) -> VaultAccountsPagedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets all vault accounts in your workspace. This endpoint returns a limited amount of results with a quick response time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.list_vault_acounts_paginated()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name_suffix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**min_amount_threshold:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[GetVaultAccountsPagedRequestOrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L205-L237">find_a_vault_account_by_id</a>(...) -> VaultAccount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the requested vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.find_a_vault_account_by_id(
    vault_account_id="vaultAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account to return type: string
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L239-L279">rename_a_vault_account</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Renames the requested vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.rename_a_vault_account(
    vault_account_id="vaultAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account to edit
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Account Name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L281-L340">list_asset_wallets_paginated</a>(...) -> PaginatedAssetWalletResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets all asset wallets at all of the vault accounts in your workspace. An asset wallet is an asset at a vault account. This method allows fast traversal of all account balances.
**Note:**
  - This API endpoint is in limited availability and available for selected customers. If you would like to get early access to this endpoint, please reach out to [Fireblocks Support](https://support.fireblocks.io/hc/en-us/requests/new?ticket_form_id=36000337220)
  - This API call is subject to [rate limits](https://developers.fireblocks.com/reference/rate-limiting).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.list_asset_wallets_paginated()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**total_amount_larger_than:** `typing.Optional[float]` — When specified, only asset wallets with total balance larger than this amount are returned.
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `typing.Optional[str]` — When specified, only asset wallets cross vault accounts that have this asset ID are returned.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Fetches the next paginated response before this element. This element is a cursor and is returned at the response of the previous page.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — Fetches the next paginated response after this element. This element is a cursor and is returned at the response of the previous page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — The maximum number of asset wallets in a single response. The default is 200 and the maximum is 1000.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L342-L375">hide_a_vault_account_in_the_console</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Hides the requested vault account from the web console view.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.hide_a_vault_account_in_the_console(
    vault_account_id="vaultAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The vault account to hide
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L377-L410">unhide_a_vault_account_in_the_console</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes a hidden vault account visible in web console view.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.unhide_a_vault_account_in_the_console(
    vault_account_id="vaultAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The vault account to unhide
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L412-L450">activate_a_wallet_in_a_vault_account</a>(...) -> CreateVaultAssetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Initiates activation for a wallet in a vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.activate_a_wallet_in_a_vault_account(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account to return, or 'default' for the default vault account
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L452-L492">set_an_aml_kyt_customer_reference_id_for_a_vault_account</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assigns an AML/KYT customer reference ID for the vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.set_an_aml_kyt_customer_reference_id_for_a_vault_account(
    vault_account_id="vaultAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The vault account ID
    
</dd>
</dl>

<dl>
<dd>

**customer_ref_id:** `typing.Optional[str]` — Customer reference ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L494-L534">turn_autofueling_on_or_off</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the autofueling property of the vault account to enabled or disabled.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.turn_autofueling_on_or_off(
    vault_account_id="vaultAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The vault account ID
    
</dd>
</dl>

<dl>
<dd>

**auto_fuel:** `typing.Optional[bool]` — Auto Fuel
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L536-L574">get_the_asset_balance_for_a_vault_account</a>(...) -> VaultAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a wallet for a specific asset of a vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.get_the_asset_balance_for_a_vault_account(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account to return
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L576-L622">create_a_new_wallet</a>(...) -> CreateVaultAssetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a wallet for a specific asset in a vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.create_a_new_wallet(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account to return, or 'default' for the default vault account
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**eos_account_name:** `typing.Optional[str]` — Optional - when creating an EOS wallet, the account name. If not provided, a random name will be generated
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L624-L670">refresh_asset_balance_data</a>(...) -> VaultAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the balance of a specific asset in a vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.refresh_asset_balance_data(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
    request={
        "key": "value"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account to return
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L672-L708">get_asset_addresses</a>(...) -> typing.List[VaultWalletAddress]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all addresses for specific asset of vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.get_asset_addresses(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account to return
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L710-L764">create_new_asset_deposit_address</a>(...) -> CreateAddressResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new deposit address for an asset of a vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.create_new_asset_deposit_address(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account to return
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — (Optional) Attach a description to the new address
    
</dd>
</dl>

<dl>
<dd>

**customer_ref_id:** `typing.Optional[str]` — Optional - Sets a customer reference ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L766-L811">get_the_maximum_spendable_amount_in_a_single_transaction</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the maximum amount of a particular asset that can be spent in a single transaction from a specified vault account (UTXO assets only, with a limitation on number of inputs embedded). Send several transactions if you want to spend more than the maximum spendable amount.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.get_the_maximum_spendable_amount_in_a_single_transaction(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account, or 'default' for the default vault account
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**manual_signging:** `typing.Optional[bool]` — False by default. The maximum number of inputs depends if the transaction will be signed by an automated co-signer server or on a mobile device.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L813-L863">update_address_description</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the description of an existing address of an asset in a vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.update_address_description(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
    address_id="addressId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**address_id:** `str` — The address for which to add a description. For XRP, use <address>:<tag>, for all other assets, use only the address
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — The address description
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L865-L915">assign_aml_customer_reference_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets an AML/KYT customer reference ID for a specific address.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.assign_aml_customer_reference_id(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
    address_id="addressId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**address_id:** `str` — The address for which to add a description. For XRP, use <address>:<tag>, for all other assets, use only the address
    
</dd>
</dl>

<dl>
<dd>

**customer_ref_id:** `typing.Optional[str]` — Customer reference ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L917-L964">convert_a_segwit_address_to_legacy_format</a>(...) -> CreateAddressResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Converts an existing segwit address to the legacy format.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.convert_a_segwit_address_to_legacy_format(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
    address_id="addressId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**address_id:** `str` — The segwit address to translate
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L966-L1004">get_utxo_unspent_inputs_information</a>(...) -> typing.List[UnspentInputsResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns unspent inputs information of an asset in a vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.get_utxo_unspent_inputs_information(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` — The ID of the vault account
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L1006-L1049">get_the_public_key_information</a>(...) -> PublicKeyInformation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the public key information based on derivation path and signing algorithm.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.get_the_public_key_information(
    derivation_path="derivationPath",
    algorithm="algorithm",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**derivation_path:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**algorithm:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**compressed:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L1051-L1102">get_the_public_key_for_a_vault_account</a>(...) -> PublicKeyInformation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the public key information for the vault account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.get_the_public_key_for_a_vault_account(
    vault_account_id="vaultAccountId",
    asset_id="assetId",
    change=1.1,
    address_index=1.1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**change:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**address_index:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**compressed:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L1104-L1143">get_asset_balance_for_chosen_assets</a>(...) -> typing.List[VaultAsset]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the assets amount summary for all accounts or filtered accounts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.get_asset_balance_for_chosen_assets()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_name_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**account_name_suffix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vaults.<a href="src/fern/vaults/client.py#L1145-L1176">get_vault_balance_by_asset</a>(...) -> VaultAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the vault balance summary for an asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.vaults.get_vault_balance_by_asset(
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ExchangeAccounts
<details><summary><code>client.exchange_accounts.<a href="src/fern/exchange_accounts/client.py#L31-L58">list_exchange_accounts</a>() -> typing.List[ExchangeAccount]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all exchange accounts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.exchange_accounts.list_exchange_accounts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exchange_accounts.<a href="src/fern/exchange_accounts/client.py#L60-L94">find_a_specific_exchange_account</a>(...) -> ExchangeAccount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an exchange account by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.exchange_accounts.find_a_specific_exchange_account(
    exchange_account_id="exchangeAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**exchange_account_id:** `str` — The ID of the exchange account to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exchange_accounts.<a href="src/fern/exchange_accounts/client.py#L96-L149">internal_tranfer_for_exchange_accounts</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Transfers funds between trading accounts under the same exchange account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.exchange_accounts.internal_tranfer_for_exchange_accounts(
    exchange_account_id="exchangeAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**exchange_account_id:** `str` — The ID of the exchange account to return
    
</dd>
</dl>

<dl>
<dd>

**asset:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**source_type:** `typing.Optional[TradingAccountType]` 
    
</dd>
</dl>

<dl>
<dd>

**dest_type:** `typing.Optional[TradingAccountType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exchange_accounts.<a href="src/fern/exchange_accounts/client.py#L151-L204">convert_exchange_account_funds_from_the_source_asset_to_the_destination_asset_coinbase_usd_to_usdc_usdc_to_usd_and_bitso_mxn_to_usd_are_supported_conversions</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.exchange_accounts.convert_exchange_account_funds_from_the_source_asset_to_the_destination_asset_coinbase_usd_to_usdc_usdc_to_usd_and_bitso_mxn_to_usd_are_supported_conversions(
    exchange_account_id="exchangeAccountId",
    src_asset="srcAsset",
    dest_asset="destAsset",
    amount=1.1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**exchange_account_id:** `str` — The ID of the exchange account. Please make sure the exchange supports conversions. To find the ID of your exchange account, use GET/exchange_accounts.
    
</dd>
</dl>

<dl>
<dd>

**src_asset:** `str` — Name of the source asset (must be in a currency that is supported for conversions in the selected exchange type that corresponds to your exchange ID)
    
</dd>
</dl>

<dl>
<dd>

**dest_asset:** `str` — Name of the destination asset (must be in a currency that is supported for conversions in the selected exchange type that corresponds to your exchange ID)
    
</dd>
</dl>

<dl>
<dd>

**amount:** `float` — The amount to transfer (in the currency of the source asset)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exchange_accounts.<a href="src/fern/exchange_accounts/client.py#L206-L244">find_an_asset_for_an_exchange_account</a>(...) -> ExchangeAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an asset for an exchange account.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.exchange_accounts.find_an_asset_for_an_exchange_account(
    exchange_account_id="exchangeAccountId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**exchange_account_id:** `str` — The ID of the exchange account to return
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## FiatAccounts
<details><summary><code>client.fiat_accounts.<a href="src/fern/fiat_accounts/client.py#L29-L56">list_fiat_accounts</a>() -> typing.List[FiatAccount]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all fiat accounts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.fiat_accounts.list_fiat_accounts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.fiat_accounts.<a href="src/fern/fiat_accounts/client.py#L58-L90">find_a_specific_fiat_account</a>(...) -> FiatAccount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a fiat account by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.fiat_accounts.find_a_specific_fiat_account(
    account_id="accountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — The ID of the fiat account to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.fiat_accounts.<a href="src/fern/fiat_accounts/client.py#L92-L129">redeem_funds_to_dda</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Redeems funds to the linked DDA.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.fiat_accounts.redeem_funds_to_dda(
    account_id="accountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — The ID of the fiat account to use
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.fiat_accounts.<a href="src/fern/fiat_accounts/client.py#L131-L168">deposit_funds_from_dda</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deposits funds from the linked DDA.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.fiat_accounts.deposit_funds_from_dda(
    account_id="accountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — The ID of the fiat account to use
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## NetworkConnections
<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L50-L93">list_network_connections</a>() -> typing.List[NetworkConnectionResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all network connections.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.list_network_connections()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L95-L159">creates_a_new_network_connection</a>(...) -> NetworkConnectionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Initiates a new network connection.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.creates_a_new_network_connection(
    local_network_id="localNetworkId",
    remote_network_id="remoteNetworkId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**local_network_id:** `str` — The network ID of the profile trying to create the connection.
    
</dd>
</dl>

<dl>
<dd>

**remote_network_id:** `str` — The network ID the profile is attempting to connect to.
    
</dd>
</dl>

<dl>
<dd>

**routing_policy:** `typing.Optional[NetworkConnectionRoutingPolicy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L161-L218">update_network_connection_routing_policy</a>(...) -> PatchNetworkConnectionsConnectionIdSetRoutingPolicyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing network connection's routing policy.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NetworkConnectionRoutingPolicy
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.update_network_connection_routing_policy(
    connection_id="connectionId",
    routing_policy=NetworkConnectionRoutingPolicy(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**connection_id:** `str` — The ID of the network connection
    
</dd>
</dl>

<dl>
<dd>

**routing_policy:** `NetworkConnectionRoutingPolicy` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L220-L266">retrieve_third_party_network_routing_validation_by_asset_type</a>(...) -> GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The Fireblocks Network allows for flexibility around incoming deposits. A receiver can receive network deposits to locations other than Fireblocks. This endpoint validates whether future transactions are routed to the displayed recipient or to a 3rd party.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.network_connections import GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.retrieve_third_party_network_routing_validation_by_asset_type(
    connection_id="connectionId",
    asset_type=GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType.CRYPTO,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**connection_id:** `str` — The ID of the network connection
    
</dd>
</dl>

<dl>
<dd>

**asset_type:** `GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType` — The destination asset type
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L268-L316">get_a_network_connection</a>(...) -> NetworkConnectionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a network connection by ID.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.get_a_network_connection(
    connection_id="connectionId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**connection_id:** `str` — The ID of the connection
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L318-L366">deletes_a_network_connection_by_id</a>(...) -> DeleteNetworkConnectionsConnectionIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing network connection specified by its connection ID.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.deletes_a_network_connection_by_id(
    connection_id="connectionId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**connection_id:** `str` — The ID of the network connection to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L368-L413">returns_all_network_i_ds_both_local_i_ds_and_discoverable_remote_i_ds</a>() -> typing.List[NetworkIdResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of all local and discoverable remote network IDs.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.returns_all_network_i_ds_both_local_i_ds_and_discoverable_remote_i_ds()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L415-L470">creates_a_new_network_id</a>(...) -> NetworkIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new Network ID.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.creates_a_new_network_id(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**routing_policy:** `typing.Optional[NetworkIdRoutingPolicy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L472-L520">returns_specific_network_id</a>(...) -> NetworkIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a network by its ID.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.returns_specific_network_id(
    network_id="networkId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**network_id:** `str` — The ID of the network
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L522-L570">deletes_specific_network_id</a>(...) -> DeleteNetworkIdsNetworkIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a network by its ID.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.deletes_specific_network_id(
    network_id="networkId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**network_id:** `str` — The ID of the network
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L572-L629">update_network_id_routing_policy</a>(...) -> PatchNetworkIdsNetworkIdSetRoutingPolicyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the routing policy of a specified network ID.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NetworkIdRoutingPolicy
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.update_network_id_routing_policy(
    network_id="networkId",
    routing_policy=NetworkIdRoutingPolicy(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**network_id:** `str` — The ID of the network
    
</dd>
</dl>

<dl>
<dd>

**routing_policy:** `NetworkIdRoutingPolicy` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L631-L684">update_network_i_ds_discoverability</a>(...) -> PatchNetworkIdsNetworkIdSetDiscoverabilityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update whether or not the network ID is discoverable by others.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.update_network_i_ds_discoverability(
    network_id="networkId",
    is_discoverable=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**network_id:** `str` — The ID of the network
    
</dd>
</dl>

<dl>
<dd>

**is_discoverable:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.network_connections.<a href="src/fern/network_connections/client.py#L686-L737">update_network_i_ds_name</a>(...) -> PatchNetworkIdsNetworkIdSetNameResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates name of a specified network ID.

**Note:** This API call is subject to Flexible Routing Schemes.

Your routing policy defines how your transactions are routed.
You can choose 1 of the 3 different schemes mentioned below for each asset type:
  - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
  - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
  - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

Default Workspace Presets:
  - Network Profile Crypto → **Custom**
  - Network Profile FIAT → **None**
  - Network Connection Crypto → **Default**
  - Network Connection FIAT → **Default**

    - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.network_connections.update_network_i_ds_name(
    network_id="networkId",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**network_id:** `str` — The ID of the network
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## InternalWallets
<details><summary><code>client.internal_wallets.<a href="src/fern/internal_wallets/client.py#L30-L59">list_internal_wallets</a>() -> typing.List[UnmanagedWallet]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a list of internal wallets.

**Note**: BTC-based assets belonging to whitelisted addresses cannot be retrieved between 00:00 UTC and 00:01 UTC daily due to third-party provider, Blockchair, being unavailable for this 60 second period. Please wait until the next minute to retrieve BTC-based assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.internal_wallets.list_internal_wallets()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.internal_wallets.<a href="src/fern/internal_wallets/client.py#L61-L100">create_an_internal_wallet</a>(...) -> UnmanagedWallet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new internal wallet with the requested name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.internal_wallets.create_an_internal_wallet()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — the wallet's display name
    
</dd>
</dl>

<dl>
<dd>

**customer_ref_id:** `typing.Optional[str]` — Optional - Sets a customer reference ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.internal_wallets.<a href="src/fern/internal_wallets/client.py#L102-L134">get_assets_for_internal_wallet</a>(...) -> UnmanagedWallet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all assets in an internal wallet by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.internal_wallets.get_assets_for_internal_wallet(
    wallet_id="walletId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The ID of the wallet to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.internal_wallets.<a href="src/fern/internal_wallets/client.py#L136-L167">delete_an_internal_wallet</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an internal wallet by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.internal_wallets.delete_an_internal_wallet(
    wallet_id="walletId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The ID of the wallet to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.internal_wallets.<a href="src/fern/internal_wallets/client.py#L169-L209">set_an_aml_kyt_customer_reference_id_for_an_internal_wallet</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets an AML/KYT customer reference ID for the specific internal wallet.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.internal_wallets.set_an_aml_kyt_customer_reference_id_for_an_internal_wallet(
    wallet_id="walletId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The wallet ID
    
</dd>
</dl>

<dl>
<dd>

**customer_ref_id:** `typing.Optional[str]` — Customer reference ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.internal_wallets.<a href="src/fern/internal_wallets/client.py#L211-L249">get_an_asset_from_an_internal_wallet</a>(...) -> WalletAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns information for an asset in an internal wallet.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.internal_wallets.get_an_asset_from_an_internal_wallet(
    wallet_id="walletId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The ID of the wallet
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.internal_wallets.<a href="src/fern/internal_wallets/client.py#L251-L302">add_an_asset_to_an_internal_wallet</a>(...) -> WalletAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds an asset to an existing internal wallet.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.internal_wallets.add_an_asset_to_an_internal_wallet(
    wallet_id="walletId",
    asset_id="assetId",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The ID of the wallet
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset to add
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` — The wallet's address or, for EOS wallets, the account name
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[str]` — for XRP wallets, the destination tag; for EOS, the memo; for the fiat providers (BLINC by BCB Group), the Bank Transfer Description
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.internal_wallets.<a href="src/fern/internal_wallets/client.py#L304-L341">delete_a_whitelisted_address_from_an_internal_wallet</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a whitelisted address (for an asset) from an internal wallet.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.internal_wallets.delete_a_whitelisted_address_from_an_internal_wallet(
    wallet_id="walletId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The ID of the wallet
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ExternalWallets
<details><summary><code>client.external_wallets.<a href="src/fern/external_wallets/client.py#L31-L58">list_external_wallets</a>() -> typing.List[UnmanagedWallet]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a list of external wallets under the workspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.external_wallets.list_external_wallets()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_wallets.<a href="src/fern/external_wallets/client.py#L60-L99">create_an_external_wallet</a>(...) -> UnmanagedWallet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new external wallet with the requested name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.external_wallets.create_an_external_wallet()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — the wallet's display name
    
</dd>
</dl>

<dl>
<dd>

**customer_ref_id:** `typing.Optional[str]` — Optional - Sets a customer reference ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_wallets.<a href="src/fern/external_wallets/client.py#L101-L133">find_an_external_wallet</a>(...) -> UnmanagedWallet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an external wallet by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.external_wallets.find_an_external_wallet(
    wallet_id="walletId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The ID of the wallet to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_wallets.<a href="src/fern/external_wallets/client.py#L135-L166">delete_an_external_wallet</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an external wallet by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.external_wallets.delete_an_external_wallet(
    wallet_id="walletId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The ID of the wallet to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_wallets.<a href="src/fern/external_wallets/client.py#L168-L208">set_an_aml_customer_reference_id_for_an_external_wallet</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets an AML/KYT customer reference ID for the specific external wallet.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.external_wallets.set_an_aml_customer_reference_id_for_an_external_wallet(
    wallet_id="walletId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The wallet ID
    
</dd>
</dl>

<dl>
<dd>

**customer_ref_id:** `typing.Optional[str]` — Customer reference ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_wallets.<a href="src/fern/external_wallets/client.py#L210-L248">get_an_asset_from_an_external_wallet</a>(...) -> ExternalWalletAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an external wallet by wallet ID and asset ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.external_wallets.get_an_asset_from_an_external_wallet(
    wallet_id="walletId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The ID of the wallet
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_wallets.<a href="src/fern/external_wallets/client.py#L250-L302">add_an_asset_to_an_external_wallet</a>(...) -> ExternalWalletAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds an asset to an existing external wallet.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.external_wallets import PostExternalWalletsWalletIdAssetIdRequestBodyAddress

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.external_wallets.add_an_asset_to_an_external_wallet(
    wallet_id="walletId",
    asset_id="assetId",
    request=PostExternalWalletsWalletIdAssetIdRequestBodyAddress(
        address="address",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The ID of the wallet
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset to add
    
</dd>
</dl>

<dl>
<dd>

**request:** `PostExternalWalletsWalletIdAssetIdRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_wallets.<a href="src/fern/external_wallets/client.py#L304-L341">delete_an_asset_from_an_external_wallet</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an external wallet asset by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.external_wallets.delete_an_asset_from_an_external_wallet(
    wallet_id="walletId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**wallet_id:** `str` — The ID of the wallet
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Contracts
<details><summary><code>client.contracts.<a href="src/fern/contracts/client.py#L30-L57">list_contracts</a>() -> typing.List[UnmanagedWallet]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a list of contracts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.contracts.list_contracts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.contracts.<a href="src/fern/contracts/client.py#L59-L89">create_a_contract</a>(...) -> UnmanagedWallet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new contract.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.contracts.create_a_contract()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — the contract's display name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.contracts.<a href="src/fern/contracts/client.py#L91-L123">find_a_specific_contract</a>(...) -> UnmanagedWallet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a contract by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.contracts.find_a_specific_contract(
    contract_id="contractId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contract_id:** `str` — The ID of the contract to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.contracts.<a href="src/fern/contracts/client.py#L125-L154">delete_a_contract</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a contract by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.contracts.delete_a_contract(
    contract_id="contractId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contract_id:** `str` — The ID of the contract to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.contracts.<a href="src/fern/contracts/client.py#L156-L192">find_a_contract_asset</a>(...) -> ExternalWalletAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a contract asset by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.contracts.find_a_contract_asset(
    contract_id="contractId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contract_id:** `str` — The ID of the contract
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.contracts.<a href="src/fern/contracts/client.py#L194-L245">add_an_asset_to_a_contract</a>(...) -> ExternalWalletAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds an asset to an existing contract.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.contracts.add_an_asset_to_a_contract(
    contract_id="contractId",
    asset_id="assetId",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contract_id:** `str` — The ID of the contract
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset to add
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` — The contract's address (or xpub) of the wallet
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[str]` — The destination tag, for XRP wallets
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.contracts.<a href="src/fern/contracts/client.py#L247-L282">delete_a_contract_asset</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a contract asset by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.contracts.delete_a_contract_asset(
    contract_id="contractId",
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contract_id:** `str` — The ID of the contract
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## BlockchainsAssets
<details><summary><code>client.blockchains_assets.<a href="src/fern/blockchains_assets/client.py#L28-L55">list_all_asset_types_supported_by_fireblocks</a>() -> typing.List[AssetTypeResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all asset types supported by Fireblocks.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blockchains_assets.list_all_asset_types_supported_by_fireblocks()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blockchains_assets.<a href="src/fern/blockchains_assets/client.py#L57-L91">estimate_the_required_fee_for_an_asset</a>(...) -> EstimatedNetworkFeeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the estimated required fee for an asset. For UTXO based assets, the response will contain the suggested fee per byte, for ETH/ETC based assets, the suggested gas price, and for XRP/XLM, the transaction fee.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blockchains_assets.estimate_the_required_fee_for_an_asset(
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The asset for which to estimate the fee
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blockchains_assets.<a href="src/fern/blockchains_assets/client.py#L93-L129">validate_destination_address</a>(...) -> ValidateAddressResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks if an address is valid (for XRP, DOT, XLM, and EOS).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blockchains_assets.validate_destination_address(
    asset_id="assetId",
    address="address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The asset of the address
    
</dd>
</dl>

<dl>
<dd>

**address:** `str` — The address to validate
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Transactions
<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L54-L157">list_transaction_history</a>(...) -> typing.List[TransactionResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the transaction history for your workspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.list_transaction_history()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**before:** `typing.Optional[str]` — Unix timestamp in milliseconds. Returns only transactions created before the specified date
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — Unix timestamp in milliseconds. Returns only transactions created after the specified date
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — You can filter by one of the statuses.
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[GetTransactionsRequestOrderBy]` 

The field to order the results by

**Note**: Ordering by a field that is not createdAt may result with transactions that receive updates as you request the next or previous pages of results, resulting with missing those transactions.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetTransactionsRequestSort]` — The direction to order the results by
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limits the number of results. If not provided, a limit of 200 will be used. The maximum allowed limit is 500
    
</dd>
</dl>

<dl>
<dd>

**source_type:** `typing.Optional[GetTransactionsRequestSourceType]` — The source type of the transaction
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `typing.Optional[str]` — The source ID of the transaction
    
</dd>
</dl>

<dl>
<dd>

**dest_type:** `typing.Optional[GetTransactionsRequestDestType]` — The destination type of the transaction
    
</dd>
</dl>

<dl>
<dd>

**dest_id:** `typing.Optional[str]` — The destination ID of the transaction
    
</dd>
</dl>

<dl>
<dd>

**assets:** `typing.Optional[str]` — A list of assets to filter by, seperated by commas
    
</dd>
</dl>

<dl>
<dd>

**tx_hash:** `typing.Optional[str]` — Returns only results with a specified txHash
    
</dd>
</dl>

<dl>
<dd>

**source_wallet_id:** `typing.Optional[str]` — Returns only results where the source is a specific end user wallet
    
</dd>
</dl>

<dl>
<dd>

**dest_wallet_id:** `typing.Optional[str]` — Returns only results where the destination is a specific end user wallet
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L159-L320">create_a_new_transaction</a>(...) -> CreateTransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new transaction.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.create_a_new_transaction()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `TransactionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**end_user_wallet_id:** `typing.Optional[typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L322-L480">estimate_transaction_fee</a>(...) -> EstimatedTransactionFeeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Estimates the transaction fee for a transaction request.
* Note: Supports all Fireblocks assets except ZCash (ZEC).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.estimate_transaction_fee()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `TransactionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L482-L516">find_a_specific_transaction_by_fireblocks_transaction_id</a>(...) -> TransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a transaction by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.find_a_specific_transaction_by_fireblocks_transaction_id(
    tx_id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tx_id:** `str` — The ID of the transaction to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L518-L552">find_a_specific_transaction_by_external_transaction_id</a>(...) -> TransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns transaction by external transaction ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.find_a_specific_transaction_by_external_transaction_id(
    external_tx_id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**external_tx_id:** `str` — The external ID of the transaction to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L554-L594">set_confirmation_threshold_by_transaction_id</a>(...) -> SetConfirmationsThresholdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Overrides the required number of confirmations for transaction completion by transaction ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.set_confirmation_threshold_by_transaction_id(
    tx_id="txId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tx_id:** `str` — The ID of the transaction
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetConfirmationsThresholdRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L596-L650">drop_eth_transaction_by_id</a>(...) -> DropTransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Drops a stuck ETH transaction and creates a replacement transaction.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.drop_eth_transaction_by_id(
    tx_id_path_param="txId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tx_id_path_param:** `str` — The ID of the transaction
    
</dd>
</dl>

<dl>
<dd>

**end_user_wallet_id:** `typing.Optional[typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**tx_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**fee_level:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**gas_price:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L652-L692">cancel_a_transaction</a>(...) -> CancelTransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancels a transaction by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.cancel_a_transaction(
    tx_id="txId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tx_id:** `str` — The ID of the transaction to cancel
    
</dd>
</dl>

<dl>
<dd>

**end_user_wallet_id:** `typing.Optional[typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L694-L734">freeze_a_transaction</a>(...) -> FreezeTransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Freezes a transaction by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.freeze_a_transaction(
    tx_id="txId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tx_id:** `str` — The ID of the transaction to freeze
    
</dd>
</dl>

<dl>
<dd>

**end_user_wallet_id:** `typing.Optional[typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L736-L776">unfreeze_a_transaction</a>(...) -> UnfreezeTransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unfreezes a transaction by ID and makes the transaction available again.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.unfreeze_a_transaction(
    tx_id="txId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tx_id:** `str` — The ID of the transaction to unfreeze
    
</dd>
</dl>

<dl>
<dd>

**end_user_wallet_id:** `typing.Optional[typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L778-L818">set_confirmation_threshold_by_transaction_hash</a>(...) -> SetConfirmationsThresholdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Overrides the required number of confirmations for transaction completion by transaction hash.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.set_confirmation_threshold_by_transaction_hash(
    tx_hash="txHash",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tx_hash:** `str` — The TxHash
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetConfirmationsThresholdRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PaymentsCrossBorderSettlement
<details><summary><code>client.payments_cross_border_settlement.<a href="src/fern/payments_cross_border_settlement/client.py#L40-L70">get_all_the_cross_border_settlement_configurations</a>() -> XbSettlementGetAllConfigsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all the cross-border settlement configurations. </br>
**Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
These endpoints are currently in beta and might be subject to changes.
If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payments_cross_border_settlement.get_all_the_cross_border_settlement_configurations()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.payments_cross_border_settlement.<a href="src/fern/payments_cross_border_settlement/client.py#L72-L134">create_a_new_cross_border_settlement_configuration</a>(...) -> XbSettlementConfigCreationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, XbSettlementCorridorId, XbSettlementConfigStepsRecord
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payments_cross_border_settlement.create_a_new_cross_border_settlement_configuration(
    name="Flow Config Example",
    corridor_id=XbSettlementCorridorId.CO_US,
    steps=XbSettlementConfigStepsRecord(),
    conversion_slippage_basis_points=75,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The name for the cross-border settlement configuration
    
</dd>
</dl>

<dl>
<dd>

**corridor_id:** `XbSettlementCorridorId` 
    
</dd>
</dl>

<dl>
<dd>

**steps:** `XbSettlementConfigStepsRecord` 
    
</dd>
</dl>

<dl>
<dd>

**conversion_slippage_basis_points:** `typing.Optional[XbSettlementConversionSlippageBasisPoints]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.payments_cross_border_settlement.<a href="src/fern/payments_cross_border_settlement/client.py#L136-L173">get_a_specific_cross_border_settlement_configuration</a>(...) -> XbSettlementGetConfigResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a specific cross-border settlement configuration.</br>
**Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
These endpoints are currently in beta and might be subject to changes.
If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payments_cross_border_settlement.get_a_specific_cross_border_settlement_configuration(
    config_id="074791cc-ef32-4920-8373-95efbeea66c5",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` — The cross-border settlement configuration ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.payments_cross_border_settlement.<a href="src/fern/payments_cross_border_settlement/client.py#L175-L233">edit_a_cross_border_settlement_configuration</a>(...) -> XbSettlementConfigEditResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Edit a cross-border settlement configuration.
Editing a configuration does not affect previously executed flows that used the configuration.
**Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
These endpoints are currently in beta and might be subject to changes.
If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, XbSettlementConfigStepsRecord
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payments_cross_border_settlement.edit_a_cross_border_settlement_configuration(
    config_id="074791cc-ef32-4920-8373-95efbeea66c5",
    name="Flow Config Example - Edited",
    steps=XbSettlementConfigStepsRecord(),
    conversion_slippage_basis_points=30,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` — The cross-border settlement configuration ID.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The name for the cross-border settlement configuration
    
</dd>
</dl>

<dl>
<dd>

**steps:** `XbSettlementConfigStepsRecord` 
    
</dd>
</dl>

<dl>
<dd>

**conversion_slippage_basis_points:** `typing.Optional[XbSettlementConversionSlippageBasisPoints]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.payments_cross_border_settlement.<a href="src/fern/payments_cross_border_settlement/client.py#L235-L273">delete_a_cross_border_settlement_configuration</a>(...) -> XbSettlementConfigDeletionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a cross-border settlement configuration.
This does not delete or remove previously executed flows that used this configuration.
**Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
These endpoints are currently in beta and might be subject to changes.
If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payments_cross_border_settlement.delete_a_cross_border_settlement_configuration(
    config_id="074791cc-ef32-4920-8373-95efbeea66c5",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` — The cross-border settlement configuration ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.payments_cross_border_settlement.<a href="src/fern/payments_cross_border_settlement/client.py#L275-L319">create_a_new_cross_border_settlement_flow</a>(...) -> XbSettlementCreateFlowResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a cross-border flow (based on a cross-border configuration) with an amount to transfer. 
The assetId is defined by the cross-border configuration.
Creating a flow triggers a calculation of the flow estimations, including FX rates, times, and fees based on the amount provided.
Creating a cross-border flow will not execute the flow.

**Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
These endpoints are currently in beta and might be subject to changes.
If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payments_cross_border_settlement.create_a_new_cross_border_settlement_flow(
    config_id="a4b0a706-4578-4467-bd5b-a852761dd2aa",
    amount="100",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `XbSettlementConfigId` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `str` — The amount to transfer in this cross-border flow. The type of asset is defined by the cross-border settlement configuration.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.payments_cross_border_settlement.<a href="src/fern/payments_cross_border_settlement/client.py#L321-L360">get_specific_cross_border_settlement_flow_details</a>(...) -> XbSettlementGetFlowResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets details for a specific cross-border settlement flow
**Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
These endpoints are currently in beta and might be subject to changes.
If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payments_cross_border_settlement.get_specific_cross_border_settlement_flow_details(
    flow_id="98fb5a8b-65ff-4f15-b89c-80910aedbfb3",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**flow_id:** `str` — The cross-border settlement flow ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.payments_cross_border_settlement.<a href="src/fern/payments_cross_border_settlement/client.py#L362-L408">execute_cross_border_settlement_flow</a>(...) -> XbSettlementFlowExecutionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send a payment flow with 'flowId' for execution.
If a differet slippage configuraion is needed for this execution than configured in the flow configuration, the request body must define the desired slippage configuration for this execution.

**Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoint includes APIs available only for customers with the Payments Engine enabled on their accounts.
These endpoints are currently in beta and might be subject to changes.
If you want to learn more about the Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payments_cross_border_settlement.execute_cross_border_settlement_flow(
    flow_id="98fb5a8b-65ff-4f15-b89c-80910aedbfb3",
    conversion_slippage_basis_points=10,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**flow_id:** `str` — The cross-border settlement flow ID.
    
</dd>
</dl>

<dl>
<dd>

**conversion_slippage_basis_points:** `typing.Optional[XbSettlementConversionSlippageBasisPoints]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PaymentsPayout
<details><summary><code>client.payments_payout.<a href="src/fern/payments_payout/client.py#L32-L113">create_a_payout_instruction_set</a>(...) -> PayoutResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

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
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PaymentAccount, PaymentAccountType, PayoutInstruction, PayeeAccount, PayeeAccountType, InstructionAmount
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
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
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**payment_account:** `PaymentAccount` 
    
</dd>
</dl>

<dl>
<dd>

**instruction_set:** `typing.List[PayoutInstruction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.payments_payout.<a href="src/fern/payments_payout/client.py#L115-L154">execute_a_payout_instruction_set</a>(...) -> DispatchPayoutResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

**Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoints include APIs available only for customers with Payments Engine enabled on their accounts. </br>
</br>These endpoints are currently in beta and might be subject to changes.</br>
</br>If you want to learn more about Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or email CSM@fireblocks.com. </br>
</br><b u>Execute a payout instruction set.</b> </u> </br>
</br>The instruction set will be verified and executed.</br>
<b><u>Source locking</br></b> </u>
If you are executing a payout instruction set from a payment account with an already active payout the active payout will complete before the new payout instruction set can be executed. </br>
You cannot execute the same payout instruction set more than once.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payments_payout.execute_a_payout_instruction_set(
    payout_id="1fe3b61f-7e1f-4a19-aff0-4f0a524d44d7",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**payout_id:** `str` — the payout id received from the creation of the payout instruction set
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.payments_payout.<a href="src/fern/payments_payout/client.py#L156-L192">get_the_status_of_a_payout_instruction_set</a>(...) -> PayoutResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

**Note:** The reference content in this section documents the Payments Engine endpoint. The Payments Engine endpoints include APIs available only for customers with Payments Engine enabled on their accounts. </br>
</br>These endpoints are currently in beta and might be subject to changes.</br>
</br>If you want to learn more about Fireblocks Payments Engine, please contact your Fireblocks Customer Success Manager or email CSM@fireblocks.com. </br>
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payments_payout.get_the_status_of_a_payout_instruction_set(
    payout_id="1fe3b61f-7e1f-4a19-aff0-4f0a524d44d7",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**payout_id:** `str` — the payout id received from the creation of the payout instruction set
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## GasStations
<details><summary><code>client.gas_stations.<a href="src/fern/gas_stations/client.py#L29-L56">get_gas_station_settings</a>() -> GasStationPropertiesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns gas station settings and ETH balance.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gas_stations.get_gas_station_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.gas_stations.<a href="src/fern/gas_stations/client.py#L58-L90">get_gas_station_settings_by_asset</a>(...) -> GasStationPropertiesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns gas station settings and balances for a requested asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gas_stations.get_gas_station_settings_by_asset(
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.gas_stations.<a href="src/fern/gas_stations/client.py#L92-L131">edit_gas_station_settings</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Configures gas station settings for ETH.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gas_stations.edit_gas_station_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `GasStationConfiguration` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.gas_stations.<a href="src/fern/gas_stations/client.py#L133-L182">edit_gas_station_settings_for_an_asset</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Configures gas station settings for a requested asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gas_stations.edit_gas_station_settings_for_an_asset(
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The ID of the asset
    
</dd>
</dl>

<dl>
<dd>

**request:** `GasStationConfiguration` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Users
<details><summary><code>client.users.<a href="src/fern/users/client.py#L26-L53">list_users</a>() -> GetUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all users for the workspace.

Please note that this endpoint is available only for API keys with Admin permissions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.list_users()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AuditLogs
<details><summary><code>client.audit_logs.<a href="src/fern/audit_logs/client.py#L26-L57">get_audit_logs</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.audit_logs import GetAuditsRequestTimePeriod

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.audit_logs.get_audit_logs(
    time_period=GetAuditsRequestTimePeriod.DAY,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**time_period:** `GetAuditsRequestTimePeriod` — The last time period to fetch audit logs
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## OffExchanges
<details><summary><code>client.off_exchanges.<a href="src/fern/off_exchanges/client.py#L33-L73">add_collateral</a>(...) -> CreateTransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

add collateral, create deposit request
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.off_exchanges.add_collateral()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**transaction_request:** `typing.Optional[TransactionRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**is_src_collateral:** `typing.Optional[bool]` — optional
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.off_exchanges.<a href="src/fern/off_exchanges/client.py#L75-L115">remove_collateral</a>(...) -> CreateTransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

remove collateral, create withdraw request
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.off_exchanges.remove_collateral()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**transaction_request:** `typing.Optional[TransactionRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**is_dst_collateral:** `typing.Optional[bool]` — optional
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.off_exchanges.<a href="src/fern/off_exchanges/client.py#L117-L151">create_settlement_for_a_trader</a>(...) -> SettlementResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

create settlement for a trader
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.off_exchanges.create_settlement_for_a_trader()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**main_exchange_account_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.off_exchanges.<a href="src/fern/off_exchanges/client.py#L153-L186">get_settlements_transactions_from_exchange</a>(...) -> GetSettlementResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

get settlements transactions from exchange
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.off_exchanges.get_settlements_transactions_from_exchange(
    main_exchange_account_id="mainExchangeAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**main_exchange_account_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.off_exchanges.<a href="src/fern/off_exchanges/client.py#L188-L222">find_a_specific_collateral_exchange_account</a>(...) -> ExchangeAccount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a collateral account by mainExchangeAccountId.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.off_exchanges.find_a_specific_collateral_exchange_account(
    main_exchange_account_id="mainExchangeAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**main_exchange_account_id:** `str` — The id of the main exchange account for which the requested collateral account is associated with
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Webhooks
<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L29-L56">resend_failed_webhooks</a>() -> ResendWebhooksResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resends all failed webhook notifications.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.webhooks.resend_failed_webhooks()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L58-L103">resend_failed_webhooks_for_a_transaction_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resends failed webhook notifications for a transaction by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.webhooks.resend_failed_webhooks_for_a_transaction_by_id(
    tx_id="txId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tx_id:** `str` — The ID of the transaction for webhooks
    
</dd>
</dl>

<dl>
<dd>

**resend_created:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**resend_status_updated:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## NfTsBeta
<details><summary><code>client.nf_ts_beta.<a href="src/fern/nf_ts_beta/client.py#L44-L131">get_owned_nf_ts</a>(...) -> GetOwnedNfTsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all tokens and their data in your workspace.

**Note**: This endpoint is now in Beta, disabled for general availability at this time.

To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.nf_ts_beta.get_owned_nf_ts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blockchain_descriptor:** `typing.Optional[GetOwnedNfTsRequestBlockchainDescriptor]` — Blockchain descriptor filter
    
</dd>
</dl>

<dl>
<dd>

**vault_account_ids:** `typing.Optional[str]` — A comma separated list of Vault Account IDs. Up to 100 are allowed in a single request
    
</dd>
</dl>

<dl>
<dd>

**ids:** `typing.Optional[str]` — A comma separated list of NFT IDs. Up to 100 are allowed in a single request.
    
</dd>
</dl>

<dl>
<dd>

**collection_ids:** `typing.Optional[str]` — A comma separated list of collection IDs. Up to 100 are allowed in a single request.
    
</dd>
</dl>

<dl>
<dd>

**page_cursor:** `typing.Optional[str]` — Page cursor to fetch
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[float]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[GetOwnedNfTsRequestSortItem, typing.Sequence[GetOwnedNfTsRequestSortItem]]]` — Sort by param, it can be one param or a list of params separated by comma
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[GetOwnedNfTsRequestOrder]` — Order direction, it can be `ASC` for ascending or `DESC` for descending
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[GetOwnedNfTsRequestStatus]` — Token ownership status
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search owned tokens and their collections. Possible criteria for search:  token name and id within the contract/collection, collection name, blockchain descriptor and name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.nf_ts_beta.<a href="src/fern/nf_ts_beta/client.py#L133-L184">refresh_nft_ownership_by_vault</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates all tokens and balances per blockchain and vault account.

**Note**: This endpoint is now in Beta, disabled for general availability at this time.

To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.nf_ts_beta import RefreshNftOwnershipByVaultRequestBlockchainDescriptor

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.nf_ts_beta.refresh_nft_ownership_by_vault(
    blockchain_descriptor=RefreshNftOwnershipByVaultRequestBlockchainDescriptor.ETH,
    vault_account_id="vaultAccountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blockchain_descriptor:** `RefreshNftOwnershipByVaultRequestBlockchainDescriptor` — Blockchain descriptor filter
    
</dd>
</dl>

<dl>
<dd>

**vault_account_id:** `str` — Vault account filter
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.nf_ts_beta.<a href="src/fern/nf_ts_beta/client.py#L186-L248">list_owned_collections</a>(...) -> ListOwnedCollectionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all collections in your workspace

**Note**: This endpoint is now in Beta, disabled for general availability at this time.

To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.nf_ts_beta.list_owned_collections()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search owned collections. Possible criteria for search: collection name, collection contract address.
    
</dd>
</dl>

<dl>
<dd>

**page_cursor:** `typing.Optional[str]` — Page cursor to fetch
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[float]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[ListOwnedCollectionsRequestSortItem, typing.Sequence[ListOwnedCollectionsRequestSortItem]]]` — Sort by param, it can be one param or a list of params separated by comma
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[ListOwnedCollectionsRequestOrder]` — Order direction, it can be `ASC` for ascending or `DESC` for descending
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.nf_ts_beta.<a href="src/fern/nf_ts_beta/client.py#L250-L284">get_nft</a>(...) -> TokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the requested token data.

**Note**: This endpoint is now in Beta, disabled for general availability at this time.

To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.nf_ts_beta.get_nft(
    id="NFT-abcdefabcdefabcdefabcdefabcdefabcdefabcd",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — NFT ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.nf_ts_beta.<a href="src/fern/nf_ts_beta/client.py#L286-L319">refresh_nft_metadata</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the latest token metadata.

**Note**: This endpoint is now in Beta, disabled for general availability at this time.

To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.nf_ts_beta.refresh_nft_metadata(
    id="NFT-abcdefabcdefabcdefabcdefabcdefabcdefabcd",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — NFT ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.nf_ts_beta.<a href="src/fern/nf_ts_beta/client.py#L321-L383">get_nf_ts</a>(...) -> GetNfTsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the requested tokens data

**Note**: This endpoint is now in Beta, disabled for general availability at this time.

To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.nf_ts_beta.get_nf_ts(
    ids="ids",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `str` — A comma separated list of NFT IDs. Up to 100 are allowed in a single request.
    
</dd>
</dl>

<dl>
<dd>

**page_cursor:** `typing.Optional[str]` — Page cursor to fetch
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[float]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[GetNfTsRequestSortItem, typing.Sequence[GetNfTsRequestSortItem]]]` — Sort by param, it can be one param or a list of params separated by comma
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[GetNfTsRequestOrder]` — Order direction, it can be `ASC` for ascending or `DESC` for descending
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.nf_ts_beta.<a href="src/fern/nf_ts_beta/client.py#L385-L429">update_token_ownership_status</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates token ownership status for a tenant, in all tenant vaults.

**Note**: This endpoint is now in Beta, disabled for general availability at this time.

To enroll in beta & enable this endpoint, contact your Fireblocks Customer Success Manager or reach out to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.nf_ts_beta import UpdateTokenOwnershipStatusDtoStatus

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.nf_ts_beta.update_token_ownership_status(
    id="NFT-abcdefabcdefabcdefabcdefabcdefabcdefabcd",
    status=UpdateTokenOwnershipStatusDtoStatus.LISTED,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — NFT ID
    
</dd>
</dl>

<dl>
<dd>

**status:** `UpdateTokenOwnershipStatusDtoStatus` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Web3Connections
<details><summary><code>client.web3connections.<a href="src/fern/web3connections/client.py#L34-L85">get</a>(...) -> GetConnectionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get open Web3 connections.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.web3connections.get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order:** `typing.Optional[GetRequestOrder]` — List order; ascending or descending.
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[GetRequestFilter]` — Parsed filter object
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetRequestSort]` — Property to sort Web3 connections by.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[float]` — Amount of results to return in the next page.
    
</dd>
</dl>

<dl>
<dd>

**next:** `typing.Optional[str]` — Cursor to the next page
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.web3connections.<a href="src/fern/web3connections/client.py#L87-L147">create</a>(...) -> CreateConnectionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Initiate a new Web3 connection.

* Note: After this succeeds, make a request to `PUT /v1/connections/wc/{id}` (below) to approve or reject the new Web3 connection.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.web3connections import CreateConnectionRequestFeeLevel

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.web3connections.create(
    vault_account_id=1,
    fee_level=CreateConnectionRequestFeeLevel.MEDIUM,
    uri="wc:77752975-906f-48f5-b59f-047826ee947e@1?bridge=https%3A%2F%2F0.bridge.walletconnect.org&key=64be99adc6086b7a729b0ec8c7e1f174927ab92e84f5c6f9527050225344a637",
    chain_ids=[
        "ETH",
        "ETH_TEST"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vault_account_id:** `float` — The ID of the vault to connect to the Web3 connection.
    
</dd>
</dl>

<dl>
<dd>

**fee_level:** `CreateConnectionRequestFeeLevel` — The default fee level. Valid values are `MEDIUM` and `HIGH`.
    
</dd>
</dl>

<dl>
<dd>

**uri:** `str` — The WalletConnect uri provided by the dapp.
    
</dd>
</dl>

<dl>
<dd>

**chain_ids:** `typing.List[str]` — The ID of the blockchain network used in the Web3 connection.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.web3connections.<a href="src/fern/web3connections/client.py#L149-L185">submit</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Submit a response to *approve* or *reject* an initiated Web3 connection.
* Note: This call is used to complete your `POST /v1/connections/wc/` request.

After this succeeds, your new Web3 connection is created and functioning.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.web3connections.submit(
    id="id",
    approve=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the initiated Web3 connection to approve.
    
</dd>
</dl>

<dl>
<dd>

**approve:** `bool` — Approval of the initiated Web3 connection.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.web3connections.<a href="src/fern/web3connections/client.py#L187-L216">remove</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a Web3 connection
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.web3connections.remove(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the existing Web3 connection to remove.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## TravelRuleBeta
<details><summary><code>client.travel_rule_beta.<a href="src/fern/travel_rule_beta/client.py#L36-L145">travel_rule_api_controller_validate</a>(...) -> TravelRuleValidateTransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validate Travel Rule transactions.

Checks what beneficiary VASP details are required by your jurisdiction and the beneficiary's jurisdiction.

**Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, TravelRuleAddress
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.travel_rule_beta.travel_rule_api_controller_validate(
    transaction_asset="BTC",
    destination="bc1qxy2kgdygjrsqtzq2n0yrf1234p83kkfjhx0wlh",
    transaction_amount="10",
    originator_vas_pdid="did:ethr:0x44957e75d6ce4a5bf37aae117da86422c848f7c2",
    originator_equals_beneficiary=False,
    travel_rule_behavior=True,
    beneficiary_vas_pdid="did:ethr:0x46a7ed5813ce735387df2bfb245bd7722e0de992",
    beneficiary_vas_pname="HelloCrypto",
    beneficiary_name="John Doe",
    beneficiary_account_number="1234-1234-1234-12234",
    beneficiary_address=TravelRuleAddress(
        street="1234 Example St",
        city="New York",
        state="NY",
        postal_code="10001",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**transaction_asset:** `str` — Transaction asset symbol BTC,ETH)
    
</dd>
</dl>

<dl>
<dd>

**destination:** `str` — Transaction destination address
    
</dd>
</dl>

<dl>
<dd>

**transaction_amount:** `str` — Transaction amount in the transaction asset
    
</dd>
</dl>

<dl>
<dd>

**originator_vas_pdid:** `str` — This is the identifier assigned to your VASP
    
</dd>
</dl>

<dl>
<dd>

**originator_equals_beneficiary:** `bool` — "True" if the originator and beneficiary is the same person and you therefore do not need to collect any information. "False" if it is a third-party transfer.
    
</dd>
</dl>

<dl>
<dd>

**travel_rule_behavior:** `bool` — This will also check if the transaction is a TRAVEL_RULE in the beneficiary VASP's jurisdiction
    
</dd>
</dl>

<dl>
<dd>

**beneficiary_vas_pdid:** `str` — This is the identifier assigned to the VASP the funds are being sent to
    
</dd>
</dl>

<dl>
<dd>

**beneficiary_vas_pname:** `str` — Beneficiary VASP name
    
</dd>
</dl>

<dl>
<dd>

**beneficiary_name:** `str` — Beneficiary  name
    
</dd>
</dl>

<dl>
<dd>

**beneficiary_account_number:** `str` — Beneficiary  name
    
</dd>
</dl>

<dl>
<dd>

**beneficiary_address:** `TravelRuleAddress` — Beneficiary  name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.travel_rule_beta.<a href="src/fern/travel_rule_beta/client.py#L147-L346">travel_rule_api_controller_validate_full</a>(...) -> TravelRuleValidateTransactionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validate Full Travel Rule transactions.

Checks for all required information on the originator and beneficiary VASPs.

**Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, TravelRuleTransactionBlockchainInfo, TravelRulePiiIvms, TravelRuleOwnershipProof
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.travel_rule_beta.travel_rule_api_controller_validate_full(
    transaction_asset="transactionAsset",
    transaction_amount="transactionAmount",
    originator_did="originatorDid",
    beneficiary_did="beneficiaryDid",
    originator_vas_pdid="originatorVASPdid",
    beneficiary_vas_pdid="beneficiaryVASPdid",
    beneficiary_vas_pname="beneficiaryVASPname",
    transaction_blockchain_info=TravelRuleTransactionBlockchainInfo(
        tx_hash="txHash",
        origin="origin",
        destination="destination",
    ),
    originator=TravelRulePiiIvms(
        full_name="fullName",
        date_of_birth="dateOfBirth",
        place_of_birth="placeOfBirth",
        address="address",
        identification_number="identificationNumber",
        nationality="nationality",
        country_of_residence="countryOfResidence",
        tax_identification_number="taxIdentificationNumber",
        customer_number="customerNumber",
    ),
    beneficiary=TravelRulePiiIvms(
        full_name="fullName",
        date_of_birth="dateOfBirth",
        place_of_birth="placeOfBirth",
        address="address",
        identification_number="identificationNumber",
        nationality="nationality",
        country_of_residence="countryOfResidence",
        tax_identification_number="taxIdentificationNumber",
        customer_number="customerNumber",
    ),
    encrypted="encrypted",
    protocol="protocol",
    notification_email="notificationEmail",
    skip_beneficiary_data_validation=True,
    travel_rule_behavior=True,
    originator_proof=TravelRuleOwnershipProof(
        type="passport",
        id="123456789",
        name="Alice",
        country="US",
        issue_date="2022-01-01",
        issuer="US Government",
    ),
    beneficiary_proof=TravelRuleOwnershipProof(
        type="passport",
        id="123456789",
        name="Alice",
        country="US",
        issue_date="2022-01-01",
        issuer="US Government",
    ),
    pii=TravelRulePiiIvms(
        full_name="fullName",
        date_of_birth="dateOfBirth",
        place_of_birth="placeOfBirth",
        address="address",
        identification_number="identificationNumber",
        nationality="nationality",
        country_of_residence="countryOfResidence",
        tax_identification_number="taxIdentificationNumber",
        customer_number="customerNumber",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**transaction_asset:** `str` — The asset involved in the transaction
    
</dd>
</dl>

<dl>
<dd>

**transaction_amount:** `str` — The amount of the transaction
    
</dd>
</dl>

<dl>
<dd>

**originator_did:** `str` — The DID of the transaction originator
    
</dd>
</dl>

<dl>
<dd>

**beneficiary_did:** `str` — The DID of the transaction beneficiary
    
</dd>
</dl>

<dl>
<dd>

**originator_vas_pdid:** `str` — The VASP ID of the transaction originator
    
</dd>
</dl>

<dl>
<dd>

**beneficiary_vas_pdid:** `str` — The VASP ID of the transaction beneficiary
    
</dd>
</dl>

<dl>
<dd>

**beneficiary_vas_pname:** `str` — The name of the VASP acting as the beneficiary
    
</dd>
</dl>

<dl>
<dd>

**transaction_blockchain_info:** `TravelRuleTransactionBlockchainInfo` — Information about the blockchain transaction
    
</dd>
</dl>

<dl>
<dd>

**originator:** `TravelRulePiiIvms` — Information about the originator of the transaction
    
</dd>
</dl>

<dl>
<dd>

**beneficiary:** `TravelRulePiiIvms` — Information about the beneficiary of the transaction
    
</dd>
</dl>

<dl>
<dd>

**encrypted:** `str` — Encrypted data related to the transaction
    
</dd>
</dl>

<dl>
<dd>

**protocol:** `str` — The protocol used to perform the travel rule
    
</dd>
</dl>

<dl>
<dd>

**notification_email:** `str` — The email address where a notification should be sent upon completion of the travel rule
    
</dd>
</dl>

<dl>
<dd>

**skip_beneficiary_data_validation:** `bool` — Whether to skip validation of beneficiary data
    
</dd>
</dl>

<dl>
<dd>

**travel_rule_behavior:** `bool` — Whether to check if the transaction is a TRAVEL_RULE in the beneficiary VASP's jurisdiction
    
</dd>
</dl>

<dl>
<dd>

**originator_proof:** `TravelRuleOwnershipProof` — Ownership proof related to the originator of the transaction
    
</dd>
</dl>

<dl>
<dd>

**beneficiary_proof:** `TravelRuleOwnershipProof` — Ownership proof related to the beneficiary of the transaction
    
</dd>
</dl>

<dl>
<dd>

**pii:** `TravelRulePiiIvms` — Personal identifiable information related to the transaction
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.travel_rule_beta.<a href="src/fern/travel_rule_beta/client.py#L348-L390">travel_rule_api_controller_find_vasp</a>(...) -> TravelRuleVasp</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get VASP Details.

Returns information about a VASP that has the specified DID.

**Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.travel_rule_beta.travel_rule_api_controller_find_vasp(
    did="did",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**did:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — CSV of fields to return (all, "blank" or see list of all field names below)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.travel_rule_beta.<a href="src/fern/travel_rule_beta/client.py#L392-L445">travel_rule_api_controller_find_all_vasp</a>(...) -> TravelRuleGetAllVasPsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get All VASPs.

Returns a list of VASPs. VASPs can be searched and sorted and results are paginated.

**Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.travel_rule_beta.travel_rule_api_controller_find_all_vasp()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order:** `typing.Optional[str]` — Field to order by
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` — Records per page
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — CSV of fields to return (all, "blank" or see list of all field names below)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.travel_rule_beta.<a href="src/fern/travel_rule_beta/client.py#L447-L491">travel_rule_api_controller_update_vasp</a>(...) -> TravelRuleUpdateVaspDetails</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update VASP Details.

Updates a VASP with the provided parameters. Use this endpoint to add your public jsonDIDkey generated by Notabene.

**Note:** The reference content in this section documents the Travel Rule beta endpoint. The beta endpoint includes APIs that are currently in preview and aren't yet generally available.

To enroll in the beta and enable this endpoint, contact your Fireblocks Customer Success Manager or send an email to [CSM@fireblocks.com](mailto:CSM@fireblocks.com).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.travel_rule_beta.travel_rule_api_controller_update_vasp(
    did="did:ethr:0x44957e75d6ce4a5bf37aae117da86422c848f7c2",
    pii_didkey="did:key:z6Mks5CZRaiooKYhq5TwtXQC1gWhwiZnmiKfFrMnYY62MhYf",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `TravelRuleUpdateVaspDetails` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PolicyEditorBeta
<details><summary><code>client.policy_editor_beta.<a href="src/fern/policy_editor_beta/client.py#L32-L61">get_the_active_policy_and_its_validation</a>() -> PolicyAndValidationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the active policy and its validation. </br>
**Note:** These endpoints are currently in beta and might be subject to changes.
If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.policy_editor_beta.get_the_active_policy_and_its_validation()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.policy_editor_beta.<a href="src/fern/policy_editor_beta/client.py#L63-L92">get_the_active_draft</a>() -> DraftReviewAndValidationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the active draft and its validation. </br>
**Note:** These endpoints are currently in beta and might be subject to changes.
If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.policy_editor_beta.get_the_active_draft()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.policy_editor_beta.<a href="src/fern/policy_editor_beta/client.py#L94-L128">send_publish_request_for_a_certain_draft_id</a>(...) -> PublishResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send publish request of certain draft id and returns the response. </br>
**Note:** These endpoints are currently in beta and might be subject to changes.
If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.policy_editor_beta.send_publish_request_for_a_certain_draft_id()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**draft_id:** `typing.Optional[str]` — draft unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.policy_editor_beta.<a href="src/fern/policy_editor_beta/client.py#L130-L167">update_the_draft_with_a_new_set_of_rules</a>(...) -> DraftReviewAndValidationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the draft and return its validation. </br>
**Note:** These endpoints are currently in beta and might be subject to changes.
If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.policy_editor_beta.update_the_draft_with_a_new_set_of_rules()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rules:** `typing.Optional[typing.List[PolicyRule]]` — rules to update the draft with
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.policy_editor_beta.<a href="src/fern/policy_editor_beta/client.py#L169-L206">send_publish_request_for_a_set_of_policy_rules</a>(...) -> PublishResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send publish request of set of policy rules and returns the response. </br>
**Note:** These endpoints are currently in beta and might be subject to changes.
If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.policy_editor_beta.send_publish_request_for_a_set_of_policy_rules()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rules:** `typing.Optional[typing.List[PolicyRule]]` — Policy rules to publish
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

