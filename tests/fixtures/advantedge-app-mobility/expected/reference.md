# Reference
## unsupported
<details><summary><code>client.unsupported.<a href="src/fern/unsupported/client.py#L30-L83">adj_app_inst_get</a>(...) -> typing.List[AdjacentAppInstanceInfo]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about this subscription.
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

client.unsupported.adj_app_inst_get()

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

**filter:** `typing.Optional[str]` — Attribute-based filtering parameters according to ETSI GS MEC 009
    
</dd>
</dl>

<dl>
<dd>

**all_fields:** `typing.Optional[str]` — Include all complex attributes in the response.
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Complex attributes to be included into the response. See clause 6.18 in ETSI GS MEC 009
    
</dd>
</dl>

<dl>
<dd>

**exclude_fields:** `typing.Optional[str]` — Complex attributes to be excluded from the response.See clause 6.18 in ETSI GS MEC 009
    
</dd>
</dl>

<dl>
<dd>

**exclude_default:** `typing.Optional[str]` — Indicates to exclude the following complex attributes from the response  See clause 6.18 in ETSI GS MEC 011 for details.
    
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

<details><summary><code>client.unsupported.<a href="src/fern/unsupported/client.py#L85-L115">app_mobility_service_der_post</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

 deregister the individual application mobility service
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

client.unsupported.app_mobility_service_der_post(
    app_mobility_service_id="appMobilityServiceId",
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

**app_mobility_service_id:** `str` — It uniquely identifies the created individual application mobility service
    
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

<details><summary><code>client.unsupported.<a href="src/fern/unsupported/client.py#L117-L160">notification_post</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

delivers a notification from the AMS resource to the subscriber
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
from fern import FernApi, MobilityProcedureNotification, AssociateId, MobilityStatus, Link, LinkType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.unsupported.notification_post(
    request=MobilityProcedureNotification(
        notification_type="notificationType",
        associate_id=[
            AssociateId()
        ],
        mobility_status=MobilityStatus.INTERHOST_MOVEOUT_TRIGGERED,
        links=Link(
            subscription=LinkType(
                href="href",
            ),
        ),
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

**request:** `InlineNotification` 
    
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

## amsi
<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L35-L88">app_mobility_service_get</a>(...) -> typing.List[RegistrationInfo]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

 Retrieve information about the registered application mobility service.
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

client.amsi.app_mobility_service_get()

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

**filter:** `typing.Optional[str]` — Attribute-based filtering parameters according to ETSI GS MEC 011
    
</dd>
</dl>

<dl>
<dd>

**all_fields:** `typing.Optional[str]` — Include all complex attributes in the response.
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Complex attributes to be included into the response. See clause 6.18 in ETSI GS MEC 011
    
</dd>
</dl>

<dl>
<dd>

**exclude_fields:** `typing.Optional[str]` — Complex attributes to be excluded from the response.See clause 6.18 in ETSI GS MEC 011
    
</dd>
</dl>

<dl>
<dd>

**exclude_default:** `typing.Optional[str]` — Indicates to exclude the following complex attributes from the response  See clause 6.18 in ETSI GS MEC 011 for details.
    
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

<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L90-L139">app_mobility_service_post</a>(...) -> RegistrationInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new application mobility service for the service requester.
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
from fern import FernApi, RegistrationInfoServiceConsumerId
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.amsi.app_mobility_service_post(
    service_consumer_id=RegistrationInfoServiceConsumerId(),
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

**request:** `RegistrationInfo` 
    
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

<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L141-L172">app_mobility_service_by_id_get</a>(...) -> RegistrationInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about this individual application mobility service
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

client.amsi.app_mobility_service_by_id_get(
    app_mobility_service_id="appMobilityServiceId",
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

**app_mobility_service_id:** `str` — It uniquely identifies the created individual application mobility service
    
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

<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L174-L229">app_mobility_service_by_id_put</a>(...) -> RegistrationInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

 update the existing individual application mobility service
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
from fern import FernApi, RegistrationInfoServiceConsumerId
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.amsi.app_mobility_service_by_id_put(
    app_mobility_service_id_="appMobilityServiceId",
    service_consumer_id=RegistrationInfoServiceConsumerId(),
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

**app_mobility_service_id:** `str` — It uniquely identifies the created individual application mobility service
    
</dd>
</dl>

<dl>
<dd>

**request:** `RegistrationInfo` 
    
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

<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L231-L261">app_mobility_service_by_id_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

 deregister the individual application mobility service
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

client.amsi.app_mobility_service_by_id_delete(
    app_mobility_service_id="appMobilityServiceId",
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

**app_mobility_service_id:** `str` — It uniquely identifies the created individual application mobility service
    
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

<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L263-L292">sub_get</a>(...) -> SubscriptionLinkList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about the subscriptions for this requestor.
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

client.amsi.sub_get(
    subscription_type="subscriptionType",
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

**subscription_type:** `str` — Query parameter to filter on a specific subscription type. Permitted values: mobility_proc or adj_app_info
    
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

<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L294-L330">sub_post</a>(...) -> InlineSubscription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new subscription to Application Mobility Service notifications.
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
from fern import FernApi, MobilityProcedureSubscription, MobilityProcedureSubscriptionFilterCriteria, SubscriptionType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.amsi.sub_post(
    request=MobilityProcedureSubscription(
        filter_criteria=MobilityProcedureSubscriptionFilterCriteria(),
        subscription_type=SubscriptionType.MOBILITY_PROCEDURE_SUBSCRIPTION,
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

**request:** `InlineSubscription` 
    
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

<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L332-L361">sub_by_id_get</a>(...) -> InlineSubscription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about this subscription.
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

client.amsi.sub_by_id_get(
    subscription_id="subscriptionId",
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

**subscription_id:** `str` — Refers to created subscription, where the AMS API allocates a unique resource name for this subscription
    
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

<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L363-L407">sub_by_id_put</a>(...) -> InlineSubscription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

update the existing individual subscription.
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
from fern import FernApi, MobilityProcedureSubscription, MobilityProcedureSubscriptionFilterCriteria, SubscriptionType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.amsi.sub_by_id_put(
    subscription_id="subscriptionId",
    request=MobilityProcedureSubscription(
        filter_criteria=MobilityProcedureSubscriptionFilterCriteria(),
        subscription_type=SubscriptionType.MOBILITY_PROCEDURE_SUBSCRIPTION,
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

**subscription_id:** `str` — Refers to created subscription, where the AMS API allocates a unique resource name for this subscription
    
</dd>
</dl>

<dl>
<dd>

**request:** `InlineSubscription` 
    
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

<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L409-L437">sub_by_id_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

cancel the existing individual subscription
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

client.amsi.sub_by_id_delete(
    subscription_id="subscriptionId",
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

**subscription_id:** `str` — Refers to created subscription, where the AMS API allocates a unique resource name for this subscription
    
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

<details><summary><code>client.amsi.<a href="src/fern/amsi/client.py#L439-L498">mec011app_termination_post</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminates itself.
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
from fern import FernApi, OperationActionType, AppTerminationNotificationLinks, LinkType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.amsi.mec011app_termination_post(
    notification_type="AppTerminationNotification",
    operation_action=OperationActionType.TERMINATING,
    max_graceful_timeout=10,
    links=AppTerminationNotificationLinks(
        subscription=LinkType(
            href="href",
        ),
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

**notification_type:** `str` — Shall be set to AppTerminationNotification.
    
</dd>
</dl>

<dl>
<dd>

**operation_action:** `OperationActionType` 
    
</dd>
</dl>

<dl>
<dd>

**max_graceful_timeout:** `int` — Maximum timeout value in seconds for graceful termination or graceful stop of an application instance.
    
</dd>
</dl>

<dl>
<dd>

**links:** `AppTerminationNotificationLinks` 
    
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

