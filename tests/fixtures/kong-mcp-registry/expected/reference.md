# Reference
## Servers
<details><summary><code>client.servers.<a href="src/fern/servers/client.py#L28-L94">list_mcp_servers</a>(...) -> ServerList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of all registered MCP servers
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
import datetime

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.servers.list_mcp_servers(
    search="filesystem",
    updated_since=datetime.datetime.fromisoformat("2025-08-07T13:15:04+00:00"),
    version="1.2.3",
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

**cursor:** `typing.Optional[str]` 

Pagination cursor for retrieving next set of results.

Cursors are opaque strings returned in the `metadata.nextCursor` field of paginated responses. Always use the exact cursor value returned by the API.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search servers by name (substring match)
    
</dd>
</dl>

<dl>
<dd>

**updated_since:** `typing.Optional[datetime.datetime]` — Filter servers updated since timestamp (RFC3339 datetime)
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Filter by version ('latest' for latest version, or an exact version like '1.2.3')
    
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

<details><summary><code>client.servers.<a href="src/fern/servers/client.py#L96-L128">list_all_versions_of_an_mcp_server</a>(...) -> ServerList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all available versions for a specific MCP server, ordered by publication date (newest first)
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.servers.list_all_versions_of_an_mcp_server(
    server_name="com.example%2Fmy-server",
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

**server_name:** `str` — URL-encoded server name (e.g., "com.example%2Fmy-server")
    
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

<details><summary><code>client.servers.<a href="src/fern/servers/client.py#L130-L168">get_specific_mcp_server_version</a>(...) -> ServerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns detailed information about a specific version of an MCP server. Use the special version `latest` to get the latest version.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.servers.get_specific_mcp_server_version(
    server_name="com.example%2Fmy-server",
    version="1.0.0",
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

**server_name:** `str` — URL-encoded server name (e.g., "com.example%2Fmy-server")
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — URL-encoded version to retrieve (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)
    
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

## Publish
<details><summary><code>client.publish.<a href="src/fern/publish/client.py#L34-L138">update_specific_mcp_server_version_optional</a>(...) -> ServerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a specific version of an MCP server in the registry.

**Note**: This endpoint is optional for registry implementations and is not implemented by the official MCP registry. It is included in the specification to standardize the update mechanism for registry implementations that choose to support it.

Authentication mechanism is registry-specific and may vary between implementations.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.publish.update_specific_mcp_server_version_optional(
    server_name="com.example%2Fmy-server",
    version_="1.0.0",
    name="io.github.user/weather",
    description="MCP server providing weather data and forecasts via OpenWeatherMap API",
    version="1.0.2",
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

**server_name:** `str` — URL-encoded server name (e.g., "com.example%2Fmy-server")
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — URL-encoded version to update (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)
    
</dd>
</dl>

<dl>
<dd>

**request:** `ServerDetail` 
    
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

<details><summary><code>client.publish.<a href="src/fern/publish/client.py#L140-L182">delete_specific_mcp_server_version_optional</a>(...) -> ServerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific version of an MCP server from the registry.

**Note**: This endpoint is optional for registry implementations and is not implemented by the official MCP registry. It is included in the specification to standardize the deletion mechanism for registry implementations that choose to support it.

Authentication mechanism is registry-specific and may vary between implementations.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.publish.delete_specific_mcp_server_version_optional(
    server_name="com.example%2Fmy-server",
    version="1.0.0",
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

**server_name:** `str` — URL-encoded server name (e.g., "com.example%2Fmy-server")
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — URL-encoded version to delete (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)
    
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

<details><summary><code>client.publish.<a href="src/fern/publish/client.py#L184-L306">publish_mcp_server_optional</a>(...) -> ServerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Publish a new MCP server to the registry or update an existing one.

**Note**: This endpoint is optional for registry implementations. Read-only registries may not provide this functionality.

Authentication mechanism is registry-specific and may vary between implementations.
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
from fern import FernApi, Repository, Package, LocalTransport_Stdio, ServerDetailMeta

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.publish.publish_mcp_server_optional(
    name="io.modelcontextprotocol/filesystem",
    description="Node.js server implementing Model Context Protocol (MCP) for filesystem operations.",
    title="Filesystem",
    repository=Repository(
        url="https://github.com/modelcontextprotocol/servers",
        source="github",
    ),
    version="1.0.2",
    packages=[
        Package(
            registry_type="npm",
            registry_base_url="https://registry.npmjs.org",
            identifier="@modelcontextprotocol/server-filesystem",
            version="1.0.2",
            transport=LocalTransport_Stdio(),
        )
    ],
    meta=ServerDetailMeta(
        io_modelcontextprotocol_registry_publisher_provided={
            "tool": "publisher-cli",
            "version": "1.2.3",
            "buildInfo": {"commit": "abc123def456", "timestamp": "2023-12-01T10:30:00Z"}
        },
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

**request:** `ServerDetail` 
    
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

