# Fern Python Library

[![fern shield](https://img.shields.io/badge/%F0%9F%8C%BF-Built%20with%20Fern-brightgreen)](https://buildwithfern.com?utm_source=github&utm_medium=github&utm_campaign=readme&utm_source=Fern%2FPython)
[![pypi](https://img.shields.io/pypi/v/fern)](https://pypi.python.org/pypi/fern)

The Fern Python library provides convenient access to the Fern APIs from Python.

## Table of Contents

- [Installation](#installation)
- [Reference](#reference)
- [Usage](#usage)
- [Environments](#environments)
- [Async Client](#async-client)
- [Exception Handling](#exception-handling)
- [Advanced](#advanced)
  - [Access Raw Response Data](#access-raw-response-data)
  - [Retries](#retries)
  - [Timeouts](#timeouts)
  - [Custom Client](#custom-client)
- [Contributing](#contributing)

## Installation

```sh
pip install fern
```

## Reference

A full reference for this library is available [here](./reference.md).

## Usage

Instantiate and use the client with the following:

```python
from fern import FernApi, BundleSchemaVersion, Maintainer, InvocationImage, Image, Credential, Parameter, ParameterDestination, BundleOutput, Action

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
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

## Environments

This SDK allows you to configure different environments for API requests.

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)
```

## Async Client

The SDK also exports an `async` client so that you can make non-blocking calls to our API. Note that if you are constructing an Async httpx client class to pass into this client, use `httpx.AsyncClient()` instead of `httpx.Client()` (e.g. for the `httpx_client` parameter of this client).

```python
import asyncio

from fern import AsyncFernApi, BundleSchemaVersion, Maintainer, InvocationImage, Image, Credential, Parameter, ParameterDestination, BundleOutput, Action

client = AsyncFernApi(
    token="<token>",
    api_key="<X-API-Key>",
)


async def main() -> None:
    await client.bundles.create_bundle(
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


asyncio.run(main())
```

## Exception Handling

When the API returns a non-success status code (4xx or 5xx response), a subclass of the following error
will be thrown.

```python
from fern.core.api_error import ApiError

try:
    client.bundles.create_bundle(...)
except ApiError as e:
    print(e.status_code)
    print(e.body)
```

## Advanced

### Access Raw Response Data

The SDK provides access to raw response data, including headers, through the `.with_raw_response` property.
The `.with_raw_response` property returns a "raw" client that can be used to access the `.headers` and `.data` attributes.

```python
from fern import FernApi

client = FernApi(...)
response = client.bundles.with_raw_response.create_bundle(...)
print(response.headers)  # access the response headers
print(response.status_code)  # access the response status code
print(response.data)  # access the underlying object
```

### Retries

The SDK is instrumented with automatic retries with exponential backoff. A request will be retried as long
as the request is deemed retryable and the number of retry attempts has not grown larger than the configured
retry limit (default: 2).

A request is deemed retryable when any of the following HTTP status codes is returned:
- [408](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/408) (Timeout)
- [409](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/409) (Conflict)
- [429](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/429) (Too Many Requests)
- [5XX](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status#server_error_responses) (All server errors, including 500)

Use the `max_retries` request option to configure this behavior.

```python
client.bundles.create_bundle(..., request_options={
    "max_retries": 1
})
```

### Timeouts

The SDK defaults to a 60 second timeout. You can configure this with a timeout option at the client or request level.

```python
from fern import FernApi

client = FernApi(..., timeout=20.0)

# Override timeout for a specific method
client.bundles.create_bundle(..., request_options={
    "timeout": 1
})
```

### Custom Client

You can override the `httpx` client to customize it for your use-case. Some common use-cases include support for proxies
and transports.

```python
import httpx
from fern import FernApi

client = FernApi(
    ...,
    httpx_client=httpx.Client(
        proxy="http://my.test.proxy.example.com",
        transport=httpx.HTTPTransport(local_address="0.0.0.0"),
    ),
)
```

## Contributing

While we value open-source contributions to this SDK, this library is generated programmatically.
Additions made directly to this library would have to be moved over to our generation code,
otherwise they would be overwritten upon the next generated release. Feel free to open a PR as
a proof of concept, but know that we will not be able to merge it as-is. We suggest opening
an issue first to discuss with us!

On the other hand, contributions to the README are always very welcome!
