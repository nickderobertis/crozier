# Reference
## Databases
<details><summary><code>client.databases.<a href="src/fern/databases/client.py#L39-L63">get_cluster_databases</a>() -> typing.List[GetClusterDatabasesResponseItem]</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.databases.get_cluster_databases()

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

<details><summary><code>client.databases.<a href="src/fern/databases/client.py#L65-L115">create_cluster_database</a>(...) -> CreateClusterDatabaseResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.databases.create_cluster_database(
    name="DatabaseOne",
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

**name:** `ClusterDatabaseName` 
    
</dd>
</dl>

<dl>
<dd>

**max_tables:** `typing.Optional[ClusterDatabaseMaxTables]` 
    
</dd>
</dl>

<dl>
<dd>

**max_columns_per_table:** `typing.Optional[ClusterDatabaseMaxColumnsPerTable]` 
    
</dd>
</dl>

<dl>
<dd>

**retention_period:** `typing.Optional[ClusterDatabaseRetentionPeriod]` 
    
</dd>
</dl>

<dl>
<dd>

**partition_template:** `typing.Optional[ClusterDatabasePartitionTemplate]` 
    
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

<details><summary><code>client.databases.<a href="src/fern/databases/client.py#L117-L145">delete_cluster_database</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.databases.delete_cluster_database(
    database_name="DatabaseOne",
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

**database_name:** `ClusterDatabaseName` — The name of the database to delete
    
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

<details><summary><code>client.databases.<a href="src/fern/databases/client.py#L147-L197">update_cluster_database</a>(...) -> UpdateClusterDatabaseResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.databases.update_cluster_database(
    database_name="DatabaseOne",
    max_tables=300,
    max_columns_per_table=150,
    retention_period=600000000000,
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

**database_name:** `ClusterDatabaseName` — The name of the database to update
    
</dd>
</dl>

<dl>
<dd>

**max_tables:** `typing.Optional[ClusterDatabaseMaxTables]` 
    
</dd>
</dl>

<dl>
<dd>

**max_columns_per_table:** `typing.Optional[ClusterDatabaseMaxColumnsPerTable]` 
    
</dd>
</dl>

<dl>
<dd>

**retention_period:** `typing.Optional[ClusterDatabaseRetentionPeriod]` 
    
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

<details><summary><code>client.databases.<a href="src/fern/databases/client.py#L199-L232">undelete_cluster_database</a>(...) -> UndeleteClusterDatabaseResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restores a previously deleted database.

This operation can only be performed on databases that have been soft-deleted and are still within the recovery window.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.databases.undelete_cluster_database(
    database_id=1000000,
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

**database_id:** `ClusterDatabaseId` — The ID of the database to undelete
    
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

<details><summary><code>client.databases.<a href="src/fern/databases/client.py#L234-L274">rename_cluster_database</a>(...) -> RenameClusterDatabaseResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Renames an existing database.

This operation can only be performed on databases that are currently active.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.databases.rename_cluster_database(
    database_name="DatabaseOne",
    name="RenamedDatabaseName",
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

**database_name:** `ClusterDatabaseName` — The name of the database to rename
    
</dd>
</dl>

<dl>
<dd>

**name:** `ClusterDatabaseName` 
    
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

## Tables
<details><summary><code>client.tables.<a href="src/fern/tables/client.py#L34-L75">create_cluster_database_table</a>(...) -> CreateClusterDatabaseTableResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.tables.create_cluster_database_table(
    database_name="DatabaseOne",
    name="TableOne",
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

**database_name:** `ClusterDatabaseName` — The name of the database to create the database table for
    
</dd>
</dl>

<dl>
<dd>

**name:** `ClusterDatabaseTableName` 
    
</dd>
</dl>

<dl>
<dd>

**partition_template:** `typing.Optional[ClusterDatabasePartitionTemplate]` 
    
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

<details><summary><code>client.tables.<a href="src/fern/tables/client.py#L77-L115">delete_cluster_database_table</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.tables.delete_cluster_database_table(
    database_name="DatabaseOne",
    table_name="TableOne",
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

**database_name:** `ClusterDatabaseName` — The name of the database that the database table belongs to
    
</dd>
</dl>

<dl>
<dd>

**table_name:** `ClusterDatabaseTableName` — The name of the database table to delete
    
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

<details><summary><code>client.tables.<a href="src/fern/tables/client.py#L117-L160">rename_cluster_database_table</a>(...) -> RenameClusterDatabaseTableResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.tables.rename_cluster_database_table(
    database_name="DatabaseOne",
    table_name="TableOne",
    name="RenamedTableName",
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

**database_name:** `ClusterDatabaseName` — The name of the database that the database table belongs to
    
</dd>
</dl>

<dl>
<dd>

**table_name:** `ClusterDatabaseTableName` — The name of the database table to rename
    
</dd>
</dl>

<dl>
<dd>

**name:** `ClusterDatabaseTableName` 
    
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

<details><summary><code>client.tables.<a href="src/fern/tables/client.py#L162-L205">undelete_cluster_database_table</a>(...) -> UndeleteClusterDatabaseTableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restores a previously deleted database table.

This operation can only be performed on tables that have been soft-deleted and are still within the recovery window.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.tables.undelete_cluster_database_table(
    database_name="DatabaseOne",
    table_id=1000000,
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

**database_name:** `ClusterDatabaseName` — The name of the database that the table belongs to
    
</dd>
</dl>

<dl>
<dd>

**table_id:** `int` — The ID of the table to undelete
    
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

## Database tokens
<details><summary><code>client.database_tokens.<a href="src/fern/database_tokens/client.py#L36-L60">get_database_tokens</a>() -> typing.List[GetDatabaseTokensResponseItem]</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.database_tokens.get_database_tokens()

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

<details><summary><code>client.database_tokens.<a href="src/fern/database_tokens/client.py#L62-L128">create_database_token</a>(...) -> CreateDatabaseTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a database token for a cluster.

The token returned on the `accessToken` property in the response can be used to authenticate query and write requests to the cluster.

### Notable behaviors

- InfluxDB might take some time--from a few seconds to a few minutes--to activate and synchronize new tokens. If a new database token doesn't immediately work (you receive a `401 Unauthorized` error) for querying or writing, wait and then try your request again.

- Token strings are viewable _only_ on token creation and aren't stored by InfluxDB; you can't recover a lost token.

#### Store secure tokens in a secret store

We recommend storing database tokens in a **secure secret store**.
For example, see how to authenticate Telegraf using tokens in your OS secret store.

If you lose a token, delete the token from InfluxDB and create a new one.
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
from fern import FernApi, DatabaseTokenPermission
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.database_tokens.create_database_token(
    description="Limited Access Token",
    permissions=[
        DatabaseTokenPermission(
            action="read",
            resource="DatabaseOne",
        ),
        DatabaseTokenPermission(
            action="write",
            resource="DatabaseTwo",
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

**description:** `DatabaseTokenDescription` 
    
</dd>
</dl>

<dl>
<dd>

**permissions:** `typing.Optional[DatabaseTokenPermissions]` 
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[DatabaseTokenExpiresAt]` 
    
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

<details><summary><code>client.database_tokens.<a href="src/fern/database_tokens/client.py#L130-L159">get_database_token</a>(...) -> GetDatabaseTokenResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.database_tokens.get_database_token(
    token_id="11111111-1111-4111-8111-111111111111",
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

**token_id:** `UuidV4` — The ID of the database token to get
    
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

<details><summary><code>client.database_tokens.<a href="src/fern/database_tokens/client.py#L161-L189">delete_database_token</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.database_tokens.delete_database_token(
    token_id="11111111-1111-4111-8111-111111111111",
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

**token_id:** `UuidV4` — The ID of the database token to delete
    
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

<details><summary><code>client.database_tokens.<a href="src/fern/database_tokens/client.py#L191-L246">update_database_token</a>(...) -> UpdateDatabaseTokenResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, DatabaseTokenPermission
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.database_tokens.update_database_token(
    token_id="11111111-1111-4111-8111-111111111111",
    description="Updated Limited Access Token",
    permissions=[
        DatabaseTokenPermission(
            action="write",
            resource="DatabaseOne",
        ),
        DatabaseTokenPermission(
            action="read",
            resource="DatabaseTwo",
        ),
        DatabaseTokenPermission(
            action="write",
            resource="DatabaseThree",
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

**token_id:** `UuidV4` — The ID of the database token to update
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[DatabaseTokenDescription]` 
    
</dd>
</dl>

<dl>
<dd>

**permissions:** `typing.Optional[DatabaseTokenPermissions]` 
    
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

