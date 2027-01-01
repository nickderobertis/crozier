# Reference
## Bundles
<details><summary><code>client.bundles.<a href="src/fern/bundles/client.py#L40-L81">list_bundles</a>(...) -> BundleListResponse</code></summary>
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

client.bundles.list_bundles()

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

**limit:** `typing.Optional[int]` — Maximum number of items to return
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip
    
</dd>
</dl>

<dl>
<dd>

**keyword:** `typing.Optional[str]` — Filter bundles by keyword
    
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

<details><summary><code>client.bundles.<a href="src/fern/bundles/client.py#L83-L312">create_bundle</a>(...) -> Bundle</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BundleSchemaVersion, Maintainer, InvocationImage, Image, Credential, Parameter, ParameterDestination, BundleOutput, Action
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.bundles.create_bundle(
    schema_version=BundleSchemaVersion.V1,
    name="my-wordpress-bundle",
    version="1.2.3",
    description="A complete WordPress installation with MySQL database",
    keywords=[
        "wordpress",
        "blog",
        "cms",
        "mysql"
    ],
    maintainers=[
        Maintainer(
            name="Jane Developer",
            email="jane@example.com",
            url="https://example.com/maintainers/jane",
        )
    ],
    license="Apache-2.0",
    invocation_images=[
        InvocationImage(
            image="example.com/my-wordpress-bundle:1.2.3",
            image_type="oci",
            content_digest="sha256:abc123def456...",
            size=52428800,
            media_type="application/vnd.oci.image.manifest.v1+json",
            labels={
                "org.opencontainers.image.title": "WordPress Bundle Installer"
            },
        )
    ],
    images={
        "wordpress": Image(
            image="wordpress:6.0",
            image_type="oci",
            description="WordPress application image",
            content_digest="sha256:wordpress123...",
        ),
        "mysql": Image(
            image="mysql:8.0",
            image_type="oci",
            description="MySQL database image",
            content_digest="sha256:mysql456...",
        )
    },
    credentials={
        "db-password": Credential(
            description="Password for the MySQL database",
            env="MYSQL_PASSWORD",
            required=True,
        ),
        "admin-key": Credential(
            description="Admin API key for WordPress",
            path="/cnab/app/credentials/admin-key",
            required=False,
            apply_to=[
                "install",
                "upgrade"
            ],
        )
    },
    parameters={
        "site-name": Parameter(
            definition="site-name-def",
            description="The name of your WordPress site",
            destination=ParameterDestination(
                env="WORDPRESS_SITE_NAME",
            ),
            required=True,
        ),
        "replica-count": Parameter(
            definition="replica-count-def",
            description="Number of WordPress replicas to deploy",
            destination=ParameterDestination(
                env="REPLICA_COUNT",
            ),
            apply_to=[
                "install",
                "upgrade"
            ],
        )
    },
    definitions={
        "site-name-def": {
            "type": "string",
            "minLength": 1,
            "maxLength": 100,
            "default": "My WordPress Site"
        },
        "replica-count-def": {
            "type": "integer",
            "minimum": 1,
            "maximum": 10,
            "default": 2
        },
        "db-connection-def": {
            "type": "string",
            "description": "Database connection string"
        }
    },
    outputs={
        "db-connection-string": BundleOutput(
            definition="db-connection-def",
            description="MySQL connection string for the application",
            path="/cnab/app/outputs/db-connection",
            apply_to=[
                "install"
            ],
        )
    },
    actions={
        "io.example.backup": Action(
            description="Creates a backup of the WordPress database and files",
            modifies=False,
            stateless=False,
        ),
        "io.example.restore": Action(
            description="Restores WordPress from a backup",
            modifies=True,
        )
    },
    custom={
        "io.example.metadata": {"category": "cms", "tier": "standard"}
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

**request:** `Bundle` 
    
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

<details><summary><code>client.bundles.<a href="src/fern/bundles/client.py#L314-L351">get_bundle</a>(...) -> Bundle</code></summary>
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

client.bundles.get_bundle(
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

**name:** `str` — Bundle name
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Specific version to retrieve
    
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

<details><summary><code>client.bundles.<a href="src/fern/bundles/client.py#L353-L588">update_bundle</a>(...) -> Bundle</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BundleSchemaVersion, Maintainer, InvocationImage, Image, Credential, Parameter, ParameterDestination, BundleOutput, Action
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.bundles.update_bundle(
    name_="name",
    schema_version=BundleSchemaVersion.V1,
    name="my-wordpress-bundle",
    version="1.2.3",
    description="A complete WordPress installation with MySQL database",
    keywords=[
        "wordpress",
        "blog",
        "cms",
        "mysql"
    ],
    maintainers=[
        Maintainer(
            name="Jane Developer",
            email="jane@example.com",
            url="https://example.com/maintainers/jane",
        )
    ],
    license="Apache-2.0",
    invocation_images=[
        InvocationImage(
            image="example.com/my-wordpress-bundle:1.2.3",
            image_type="oci",
            content_digest="sha256:abc123def456...",
            size=52428800,
            media_type="application/vnd.oci.image.manifest.v1+json",
            labels={
                "org.opencontainers.image.title": "WordPress Bundle Installer"
            },
        )
    ],
    images={
        "wordpress": Image(
            image="wordpress:6.0",
            image_type="oci",
            description="WordPress application image",
            content_digest="sha256:wordpress123...",
        ),
        "mysql": Image(
            image="mysql:8.0",
            image_type="oci",
            description="MySQL database image",
            content_digest="sha256:mysql456...",
        )
    },
    credentials={
        "db-password": Credential(
            description="Password for the MySQL database",
            env="MYSQL_PASSWORD",
            required=True,
        ),
        "admin-key": Credential(
            description="Admin API key for WordPress",
            path="/cnab/app/credentials/admin-key",
            required=False,
            apply_to=[
                "install",
                "upgrade"
            ],
        )
    },
    parameters={
        "site-name": Parameter(
            definition="site-name-def",
            description="The name of your WordPress site",
            destination=ParameterDestination(
                env="WORDPRESS_SITE_NAME",
            ),
            required=True,
        ),
        "replica-count": Parameter(
            definition="replica-count-def",
            description="Number of WordPress replicas to deploy",
            destination=ParameterDestination(
                env="REPLICA_COUNT",
            ),
            apply_to=[
                "install",
                "upgrade"
            ],
        )
    },
    definitions={
        "site-name-def": {
            "type": "string",
            "minLength": 1,
            "maxLength": 100,
            "default": "My WordPress Site"
        },
        "replica-count-def": {
            "type": "integer",
            "minimum": 1,
            "maximum": 10,
            "default": 2
        },
        "db-connection-def": {
            "type": "string",
            "description": "Database connection string"
        }
    },
    outputs={
        "db-connection-string": BundleOutput(
            definition="db-connection-def",
            description="MySQL connection string for the application",
            path="/cnab/app/outputs/db-connection",
            apply_to=[
                "install"
            ],
        )
    },
    actions={
        "io.example.backup": Action(
            description="Creates a backup of the WordPress database and files",
            modifies=False,
            stateless=False,
        ),
        "io.example.restore": Action(
            description="Restores WordPress from a backup",
            modifies=True,
        )
    },
    custom={
        "io.example.metadata": {"category": "cms", "tier": "standard"}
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

**name:** `str` — Bundle name
    
</dd>
</dl>

<dl>
<dd>

**request:** `Bundle` 
    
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

<details><summary><code>client.bundles.<a href="src/fern/bundles/client.py#L590-L626">delete_bundle</a>(...)</code></summary>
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

client.bundles.delete_bundle(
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

**name:** `str` — Bundle name
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Specific version to retrieve
    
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

<details><summary><code>client.bundles.<a href="src/fern/bundles/client.py#L628-L678">execute_bundle_action</a>(...) -> Claim</code></summary>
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

client.bundles.execute_bundle_action(
    name="name",
    action="action",
    parameters={
        "site-name": "My New WordPress Site",
        "replica-count": 3
    },
    credentials={
        "db-password": "secure-password-here"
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

**name:** `str` — Bundle name
    
</dd>
</dl>

<dl>
<dd>

**action:** `str` — Action to execute (install, upgrade, uninstall, or custom action)
    
</dd>
</dl>

<dl>
<dd>

**parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Parameter values for the action
    
</dd>
</dl>

<dl>
<dd>

**credentials:** `typing.Optional[typing.Dict[str, str]]` — Credential values for the action
    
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

## Claims
<details><summary><code>client.claims.<a href="src/fern/claims/client.py#L32-L77">list_claims</a>(...) -> ClaimListResponse</code></summary>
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

client.claims.list_claims()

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

**installation:** `typing.Optional[str]` — Filter by installation name
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[str]` — Filter by action type
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip
    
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

<details><summary><code>client.claims.<a href="src/fern/claims/client.py#L79-L175">create_claim</a>(...) -> Claim</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Bundle, BundleSchemaVersion, InvocationImage
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.claims.create_claim(
    id="01HQXYZ123456789ABCDEFGH",
    installation="my-wordpress-prod",
    action="install",
    bundle=Bundle(
        schema_version=BundleSchemaVersion.V1,
        name="my-wordpress-bundle",
        version="1.2.3",
        invocation_images=[
            InvocationImage(
                image="example.com/my-wordpress-bundle:1.2.3",
                image_type="oci",
            )
        ],
    ),
    bundle_reference="example.com/my-wordpress-bundle:1.2.3",
    revision="01HQXYZ123456789ABCDEFGI",
    created=datetime.datetime.fromisoformat("2024-01-15T10:30:00+00:00"),
    parameters={
        "site-name": "My Production Blog",
        "replica-count": 3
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

**request:** `Claim` 
    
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

<details><summary><code>client.claims.<a href="src/fern/claims/client.py#L177-L205">get_claim</a>(...) -> Claim</code></summary>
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

client.claims.get_claim(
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

**id:** `str` — Claim ID (ULID)
    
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

## Claim Results
<details><summary><code>client.claim_results.<a href="src/fern/claim_results/client.py#L27-L57">list_claim_results</a>(...) -> ClaimResultListResponse</code></summary>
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

client.claim_results.list_claim_results(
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

**id:** `str` — Claim ID (ULID)
    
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

<details><summary><code>client.claim_results.<a href="src/fern/claim_results/client.py#L59-L87">get_claim_result</a>(...) -> ClaimResult</code></summary>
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

client.claim_results.get_claim_result(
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

**id:** `str` — Result ID (ULID)
    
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

## Status
<details><summary><code>client.status.<a href="src/fern/status/client.py#L27-L50">list_installations</a>() -> StatusListResponse</code></summary>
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

client.status.list_installations()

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

<details><summary><code>client.status.<a href="src/fern/status/client.py#L52-L80">get_installation_status</a>(...) -> Status</code></summary>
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

client.status.get_installation_status(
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

**name:** `str` — Installation name
    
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

