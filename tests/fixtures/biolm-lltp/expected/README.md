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
from fern import FernApi, OrderEnvelopeMessageType, RequirementInstance, RequirementType, AssignedTo, RequirementStatus, LltpVersion, Participant, ParticipantRole, BiosecurityBlock, BiosecurityAttestation, BiosecurityStatus, Lineage
import datetime

client = FernApi()

client.orders.submit_order(
    message_type=OrderEnvelopeMessageType.ORDER,
    service_id="service_id",
    requirements=[
        RequirementInstance(
            requirement_id="requirement_id",
            type=RequirementType.DATA,
            assigned_to=AssignedTo.REQUESTER,
            status=RequirementStatus.AWAITING,
        )
    ],
    payload={
        "key": "value"
    },
    lltp_version=LltpVersion.ZERO1,
    message_id="message_id",
    order_id="order_id",
    timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    sender=Participant(
        id="id",
        role=ParticipantRole.DESIGN_PROVIDER,
    ),
    recipient=Participant(
        id="id",
        role=ParticipantRole.DESIGN_PROVIDER,
    ),
    biosecurity=BiosecurityBlock(
        attestations=[
            BiosecurityAttestation(
                hop=1,
                screened_by="screened_by",
                status=BiosecurityStatus.CLEARED,
                token="token",
                screened_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            )
        ],
    ),
    lineage=Lineage(
        root_order_id="root_order_id",
        parent_order_id="parent_order_id",
        depth=1,
        chain=[
            "chain"
        ],
    ),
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
import datetime

from fern import AsyncFernApi, OrderEnvelopeMessageType, RequirementInstance, RequirementType, AssignedTo, RequirementStatus, LltpVersion, Participant, ParticipantRole, BiosecurityBlock, BiosecurityAttestation, BiosecurityStatus, Lineage

client = AsyncFernApi()


async def main() -> None:
    await client.orders.submit_order(
        message_type=OrderEnvelopeMessageType.ORDER,
        service_id="service_id",
        requirements=[
            RequirementInstance(
                requirement_id="requirement_id",
                type=RequirementType.DATA,
                assigned_to=AssignedTo.REQUESTER,
                status=RequirementStatus.AWAITING,
            )
        ],
        payload={
            "key": "value"
        },
        lltp_version=LltpVersion.ZERO1,
        message_id="message_id",
        order_id="order_id",
        timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        sender=Participant(
            id="id",
            role=ParticipantRole.DESIGN_PROVIDER,
        ),
        recipient=Participant(
            id="id",
            role=ParticipantRole.DESIGN_PROVIDER,
        ),
        biosecurity=BiosecurityBlock(
            attestations=[
                BiosecurityAttestation(
                    hop=1,
                    screened_by="screened_by",
                    status=BiosecurityStatus.CLEARED,
                    token="token",
                    screened_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
                )
            ],
        ),
        lineage=Lineage(
            root_order_id="root_order_id",
            parent_order_id="parent_order_id",
            depth=1,
            chain=[
                "chain"
            ],
        ),
    )


asyncio.run(main())
```

## Exception Handling

When the API returns a non-success status code (4xx or 5xx response), a subclass of the following error
will be thrown.

```python
from fern.core.api_error import ApiError

try:
    client.orders.submit_order(...)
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
response = client.orders.with_raw_response.submit_order(...)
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
client.orders.submit_order(..., request_options={
    "max_retries": 1
})
```

### Timeouts

The SDK defaults to a 60 second timeout. You can configure this with a timeout option at the client or request level.

```python
from fern import FernApi

client = FernApi(..., timeout=20.0)

# Override timeout for a specific method
client.orders.submit_order(..., request_options={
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
