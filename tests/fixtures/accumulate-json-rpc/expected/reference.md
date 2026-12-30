# Reference
<details><summary><code>client.<a href="src/fern/client.py#L129-L165">query_an_account_or_message</a>(...) -> GetQueryIdResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.query_an_account_or_message(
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

**id:** `Url` — The ID of the account or message
    
</dd>
</dl>

<dl>
<dd>

**include_receipt:** `typing.Optional[bool]` — Whether to include a receipt
    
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

<details><summary><code>client.<a href="src/fern/client.py#L167-L194">query_an_account_or_messages_chains</a>(...) -> GetQueryIdChainResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.query_an_account_or_messages_chains(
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

**id:** `Url` — The ID of the account or message
    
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

<details><summary><code>client.<a href="src/fern/client.py#L196-L251">query_an_accounts_chain</a>(...) -> GetQueryIdChainNameResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Queries the state or range of entries of the given chain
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
    environment=FernApiEnvironment.DEFAULT,
)

client.query_an_accounts_chain(
    id="id",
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The chain name
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[float]` — The start of the range
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[float]` — The size of the range
    
</dd>
</dl>

<dl>
<dd>

**from_end:** `typing.Optional[bool]` — Whether to start querying from the beginning or end
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[bool]` — Whether to resolve chain values
    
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

<details><summary><code>client.<a href="src/fern/client.py#L253-L299">query_a_chain_entry_by_index</a>(...) -> ChainEntryRecord</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.query_a_chain_entry_by_index(
    id="id",
    name="name",
    index=1.1,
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The chain name
    
</dd>
</dl>

<dl>
<dd>

**index:** `float` — The entry index
    
</dd>
</dl>

<dl>
<dd>

**include_receipt:** `typing.Optional[bool]` — Whether to include a receipt
    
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

<details><summary><code>client.<a href="src/fern/client.py#L301-L347">look_up_a_chain_entry_by_value</a>(...) -> ChainEntryRecord</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.look_up_a_chain_entry_by_value(
    id="id",
    name="name",
    value="value",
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The chain name
    
</dd>
</dl>

<dl>
<dd>

**value:** `Bytes` — The entry value
    
</dd>
</dl>

<dl>
<dd>

**include_receipt:** `typing.Optional[bool]` — Whether to include a receipt
    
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

<details><summary><code>client.<a href="src/fern/client.py#L349-L399">query_a_data_account</a>(...) -> GetQueryIdDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Queries the latest entry or a range of entries of the given data account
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
    environment=FernApiEnvironment.DEFAULT,
)

client.query_a_data_account(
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[float]` — The start of the range
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[float]` — The size of the range
    
</dd>
</dl>

<dl>
<dd>

**from_end:** `typing.Optional[bool]` — Whether to start querying from the beginning or end
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[bool]` — Whether to resolve chain values
    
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

<details><summary><code>client.<a href="src/fern/client.py#L401-L432">query_a_data_entry_by_index</a>(...) -> GetQueryIdDataIndexIndexResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.query_a_data_entry_by_index(
    id="id",
    index=1.1,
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**index:** `float` — The entry index
    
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

<details><summary><code>client.<a href="src/fern/client.py#L434-L465">look_up_a_data_entry_by_hash</a>(...) -> GetQueryIdDataEntryHashResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.look_up_a_data_entry_by_hash(
    id="id",
    hash="hash",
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**hash:** `Hash` — The entry hash
    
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

<details><summary><code>client.<a href="src/fern/client.py#L467-L515">query_an_identitys_directory_entries</a>(...) -> GetQueryIdDirectoryResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.query_an_identitys_directory_entries(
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[float]` — The start of the range
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[float]` — The size of the range
    
</dd>
</dl>

<dl>
<dd>

**from_end:** `typing.Optional[bool]` — Whether to start querying from the beginning or end
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[bool]` — Whether to resolve accounts
    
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

<details><summary><code>client.<a href="src/fern/client.py#L517-L565">query_an_accounts_pending_transactions</a>(...) -> GetQueryIdPendingResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.query_an_accounts_pending_transactions(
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[float]` — The start of the range
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[float]` — The size of the range
    
</dd>
</dl>

<dl>
<dd>

**from_end:** `typing.Optional[bool]` — Whether to start querying from the beginning or end
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[bool]` — Whether to resolve transactions
    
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

<details><summary><code>client.<a href="src/fern/client.py#L567-L608">list_minor_blocks</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.list_minor_blocks()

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

**start:** `typing.Optional[float]` — The start of the range
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[float]` — The size of the range
    
</dd>
</dl>

<dl>
<dd>

**from_end:** `typing.Optional[bool]` — Whether to start querying from the beginning or end
    
</dd>
</dl>

<dl>
<dd>

**omit_empty:** `typing.Optional[bool]` — Whether to omit or include empty blocks
    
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

<details><summary><code>client.<a href="src/fern/client.py#L610-L651">list_major_blocks</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.list_major_blocks()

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

**start:** `typing.Optional[float]` — The start of the range
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[float]` — The size of the range
    
</dd>
</dl>

<dl>
<dd>

**from_end:** `typing.Optional[bool]` — Whether to start querying from the beginning or end
    
</dd>
</dl>

<dl>
<dd>

**omit_empty:** `typing.Optional[bool]` — Whether to omit or include empty blocks
    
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

<details><summary><code>client.<a href="src/fern/client.py#L653-L700">query_a_minor_block</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.query_a_minor_block(
    index=1.1,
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

**index:** `float` — The minor block index
    
</dd>
</dl>

<dl>
<dd>

**entry_start:** `typing.Optional[float]` — The start of the entry range
    
</dd>
</dl>

<dl>
<dd>

**entry_count:** `typing.Optional[float]` — The size of the entry range
    
</dd>
</dl>

<dl>
<dd>

**entry_from_end:** `typing.Optional[bool]` — Whether to start querying entries from the beginning or end
    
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

<details><summary><code>client.<a href="src/fern/client.py#L702-L754">query_a_major_block</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.query_a_major_block(
    index=1.1,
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

**index:** `float` — The major block index
    
</dd>
</dl>

<dl>
<dd>

**minor_start:** `typing.Optional[float]` — The start of the minor block range
    
</dd>
</dl>

<dl>
<dd>

**minor_count:** `typing.Optional[float]` — The size of the minor block range
    
</dd>
</dl>

<dl>
<dd>

**minor_from_end:** `typing.Optional[bool]` — Whether to start querying minor blocks from the beginning or end
    
</dd>
</dl>

<dl>
<dd>

**omit_empty:** `typing.Optional[bool]` — Whether to omit or include empty blocks
    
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

<details><summary><code>client.<a href="src/fern/client.py#L756-L796">search_an_account_for_an_anchor</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.search_an_account_for_an_anchor(
    id="id",
    value="value",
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**value:** `Hash` — The anchor value
    
</dd>
</dl>

<dl>
<dd>

**include_receipt:** `typing.Optional[bool]` — Whether to include a receipt
    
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

<details><summary><code>client.<a href="src/fern/client.py#L798-L838">search_an_account_for_a_public_key</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.search_an_account_for_a_public_key(
    id="id",
    value="value",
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**value:** `GetSearchIdPublicKeyValueRequestValue` — An address, public key, or public key hash
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[SignatureType]` — The type of the public key
    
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

<details><summary><code>client.<a href="src/fern/client.py#L840-L870">search_an_account_for_a_delegate</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.search_an_account_for_a_delegate(
    id="id",
    value="value",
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

**id:** `Url` — The account ID
    
</dd>
</dl>

<dl>
<dd>

**value:** `Url` — The delegate URL
    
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

<details><summary><code>client.<a href="src/fern/client.py#L872-L919">submit_a_transaction</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.submit_a_transaction()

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

**verify:** `typing.Optional[bool]` — Verify the envelope is well-formed
    
</dd>
</dl>

<dl>
<dd>

**wait:** `typing.Optional[bool]` — Block until the envelope has been submitted to or rejected by the consensus engine
    
</dd>
</dl>

<dl>
<dd>

**signatures:** `typing.Optional[typing.List[Signature]]` 
    
</dd>
</dl>

<dl>
<dd>

**transaction:** `typing.Optional[typing.List[Transaction]]` 
    
</dd>
</dl>

<dl>
<dd>

**messages:** `typing.Optional[typing.List[Message]]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L921-L971">api_v3query</a>(...) -> PostV3Response</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PostV3RequestJsonrpc, PostV3RequestMethod, PostV3RequestParams
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.api_v3query(
    jsonrpc=PostV3RequestJsonrpc.TWO0,
    method=PostV3RequestMethod.QUERY,
    id=1,
    params=PostV3RequestParams(
        scope="acc://accumulate.acme",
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

**jsonrpc:** `typing.Optional[PostV3RequestJsonrpc]` 
    
</dd>
</dl>

<dl>
<dd>

**method:** `typing.Optional[PostV3RequestMethod]` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**params:** `typing.Optional[PostV3RequestParams]` 
    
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

