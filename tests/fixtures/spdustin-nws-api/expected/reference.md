# Reference
## Alerts
<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L49-L146">get_active_alerts</a>(...) -> AlertCollectionGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_active_alerts()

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

**status:** `typing.Optional[typing.Union[GetActiveAlertsRequestStatusItem, typing.Sequence[GetActiveAlertsRequestStatusItem]]]` — Status (actual, exercise, system, test, draft)
    
</dd>
</dl>

<dl>
<dd>

**message_type:** `typing.Optional[typing.Union[GetActiveAlertsRequestMessageTypeItem, typing.Sequence[GetActiveAlertsRequestMessageTypeItem]]]` — Message type (alert, update, cancel)
    
</dd>
</dl>

<dl>
<dd>

**event:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Event name
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Event code
    
</dd>
</dl>

<dl>
<dd>

**area:** `typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]` — State/territory code or marine area code This parameter is incompatible with the following parameters: point, region, region_type, zone
    
</dd>
</dl>

<dl>
<dd>

**point:** `typing.Optional[PointString]` — Point (latitude,longitude) This parameter is incompatible with the following parameters: area, region, region_type, zone
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[typing.Union[MarineRegionCode, typing.Sequence[MarineRegionCode]]]` — Marine region code This parameter is incompatible with the following parameters: area, point, region_type, zone
    
</dd>
</dl>

<dl>
<dd>

**region_type:** `typing.Optional[GetActiveAlertsRequestRegionType]` — Region type (land or marine) This parameter is incompatible with the following parameters: area, point, region, zone
    
</dd>
</dl>

<dl>
<dd>

**zone:** `typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]]` — Zone ID (forecast or county) This parameter is incompatible with the following parameters: area, point, region, region_type
    
</dd>
</dl>

<dl>
<dd>

**urgency:** `typing.Optional[typing.Union[AlertUrgency, typing.Sequence[AlertUrgency]]]` — Urgency (immediate, expected, future, past, unknown)
    
</dd>
</dl>

<dl>
<dd>

**severity:** `typing.Optional[typing.Union[AlertSeverity, typing.Sequence[AlertSeverity]]]` — Severity (extreme, severe, moderate, minor, unknown)
    
</dd>
</dl>

<dl>
<dd>

**certainty:** `typing.Optional[typing.Union[AlertCertainty, typing.Sequence[AlertCertainty]]]` — Certainty (observed, likely, possible, unlikely, unknown)
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit
    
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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L148-L170">get_active_alerts_count</a>() -> AlertsActiveCount</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_active_alerts_count()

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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L172-L201">get_active_alerts_by_zone</a>(...) -> AlertCollectionGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_active_alerts_by_zone(
    zone_id="zoneId",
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

**zone_id:** `NwsZoneId` — NWS public zone/county identifier
    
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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L203-L232">get_active_alerts_by_area</a>(...) -> AlertCollectionGeoJson</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AreaCode
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_active_alerts_by_area(
    area=AreaCode.AL,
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

**area:** `AreaCode` — State or Marine Area ID
    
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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L234-L263">get_active_alerts_by_marine_region</a>(...) -> AlertCollectionGeoJson</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MarineRegionCode
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_active_alerts_by_marine_region(
    region=MarineRegionCode.AL,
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

**region:** `MarineRegionCode` — Marine region ID
    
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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L265-L287">get_alert_types</a>() -> AlertsTypes</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_alert_types()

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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L289-L316">get_alert</a>(...) -> AlertGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_alert(
    id="urn:oid:2.49.0.1.840.0.404b3149af6da23b497bb9705fadc6ead564a967.005.1",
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

**id:** `AlertId` — Alert identifier
    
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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L318-L347">get_cwas_by_cwsu</a>(...) -> CenterWeatherAdvisoryCollectionGeoJson</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsCenterWeatherServiceUnitId
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_cwas_by_cwsu(
    cwsu_id=NwsCenterWeatherServiceUnitId.ZAB,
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

**cwsu_id:** `NwsCenterWeatherServiceUnitId` — NWS CWSU ID
    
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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L349-L397">get_cwas_by_cwsu_for_date_and_sequence</a>(...) -> CenterWeatherAdvisoryGeoJson</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsCenterWeatherServiceUnitId
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_cwas_by_cwsu_for_date_and_sequence(
    cwsu_id=NwsCenterWeatherServiceUnitId.ZAB,
    date=datetime.date.fromisoformat("2025-02-23"),
    sequence=1,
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

**cwsu_id:** `NwsCenterWeatherServiceUnitId` — NWS CWSU ID
    
</dd>
</dl>

<dl>
<dd>

**date:** `Date` — Date (YYYY-MM-DD format)
    
</dd>
</dl>

<dl>
<dd>

**sequence:** `int` — Sequence number
    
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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L399-L457">get_sigmets</a>(...) -> SigmetCollectionGeoJson</code></summary>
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
import datetime

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_sigmets(
    start="0419",
    end="0419",
    date=datetime.date.fromisoformat("2025-02-23"),
    atsu="KKCI",
    sequence="29W",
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

**start:** `typing.Optional[Time]` — Start time
    
</dd>
</dl>

<dl>
<dd>

**end:** `typing.Optional[Time]` — End time
    
</dd>
</dl>

<dl>
<dd>

**date:** `typing.Optional[Date]` — Date (YYYY-MM-DD format)
    
</dd>
</dl>

<dl>
<dd>

**atsu:** `typing.Optional[AtsuIdentifier]` — ATSU identifier
    
</dd>
</dl>

<dl>
<dd>

**sequence:** `typing.Optional[SigmetSequenceNumber]` — SIGMET sequence number
    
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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L459-L488">get_sigmets_by_atsu</a>(...) -> SigmetCollectionGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_sigmets_by_atsu(
    atsu="KKCI",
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

**atsu:** `AtsuIdentifier` — ATSU identifier
    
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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L490-L527">get_sigmets_by_atsu_for_date</a>(...) -> SigmetCollectionGeoJson</code></summary>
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
import datetime

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_sigmets_by_atsu_for_date(
    atsu="KKCI",
    date=datetime.date.fromisoformat("2025-02-23"),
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

**atsu:** `AtsuIdentifier` — ATSU identifier
    
</dd>
</dl>

<dl>
<dd>

**date:** `Date` — Date (YYYY-MM-DD format)
    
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

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L529-L570">get_sigmet</a>(...) -> SigmetGeoJson</code></summary>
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
import datetime

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alerts.get_sigmet(
    atsu="KKCI",
    date=datetime.date.fromisoformat("2025-02-23"),
    time="0419",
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

**atsu:** `AtsuIdentifier` — ATSU identifier
    
</dd>
</dl>

<dl>
<dd>

**date:** `Date` — Date (YYYY-MM-DD format)
    
</dd>
</dl>

<dl>
<dd>

**time:** `Time` — Time (HHMM format). This time is always specified in UTC (Zulu) time.
    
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

## Geographic
<details><summary><code>client.geographic.<a href="src/fern/geographic/client.py#L36-L65">get_cwsu</a>(...) -> CenterWeatherServiceUnitJsonLd</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsCenterWeatherServiceUnitId
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.geographic.get_cwsu(
    cwsu_id=NwsCenterWeatherServiceUnitId.ZAB,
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

**cwsu_id:** `NwsCenterWeatherServiceUnitId` — NWS CWSU ID
    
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

<details><summary><code>client.geographic.<a href="src/fern/geographic/client.py#L67-L114">get_gridpoint_observation_stations</a>(...) -> ObservationStationCollectionGeoJson</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsForecastOfficeId
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.geographic.get_gridpoint_observation_stations(
    wfo=NwsForecastOfficeId.AKQ,
    gridpoint="gridpoint",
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

**wfo:** `NwsForecastOfficeId` — Forecast office ID
    
</dd>
</dl>

<dl>
<dd>

**gridpoint:** `str` — Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Pagination cursor
    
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

<details><summary><code>client.geographic.<a href="src/fern/geographic/client.py#L116-L184">get_zones</a>(...) -> ZoneCollectionGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.geographic.get_zones()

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

**id:** `typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]]` — Zone ID (forecast or county)
    
</dd>
</dl>

<dl>
<dd>

**area:** `typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]` — State/marine area code
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[typing.Union[RegionCode, typing.Sequence[RegionCode]]]` — Region code
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[typing.Union[NwsZoneType, typing.Sequence[NwsZoneType]]]` — Zone type
    
</dd>
</dl>

<dl>
<dd>

**point:** `typing.Optional[PointString]` — Point (latitude,longitude)
    
</dd>
</dl>

<dl>
<dd>

**include_geometry:** `typing.Optional[bool]` — Include geometry in results (true/false)
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit
    
</dd>
</dl>

<dl>
<dd>

**effective:** `typing.Optional[datetime.datetime]` — Effective date/time
    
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

<details><summary><code>client.geographic.<a href="src/fern/geographic/client.py#L186-L261">get_zones_by_type</a>(...) -> ZoneCollectionGeoJson</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsZoneType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.geographic.get_zones_by_type(
    type_path_param=NwsZoneType.LAND,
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

**type_path_param:** `NwsZoneType` — Zone type
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]]` — Zone ID (forecast or county)
    
</dd>
</dl>

<dl>
<dd>

**area:** `typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]` — State/marine area code
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[typing.Union[RegionCode, typing.Sequence[RegionCode]]]` — Region code
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[typing.Union[NwsZoneType, typing.Sequence[NwsZoneType]]]` — Zone type
    
</dd>
</dl>

<dl>
<dd>

**point:** `typing.Optional[PointString]` — Point (latitude,longitude)
    
</dd>
</dl>

<dl>
<dd>

**include_geometry:** `typing.Optional[bool]` — Include geometry in results (true/false)
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit
    
</dd>
</dl>

<dl>
<dd>

**effective:** `typing.Optional[datetime.datetime]` — Effective date/time
    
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

## Products
<details><summary><code>client.products.<a href="src/fern/products/client.py#L34-L56">get_glossary_terms</a>() -> Glossary</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_glossary_terms()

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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L58-L91">get_office_headline</a>(...) -> OfficeHeadline</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsOfficeId
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_office_headline(
    office_id=NwsOfficeId.ARH,
    headline_id="headlineId",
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

**office_id:** `NwsOfficeId` — NWS office ID
    
</dd>
</dl>

<dl>
<dd>

**headline_id:** `str` — Headline record ID
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L93-L122">get_office_headlines</a>(...) -> OfficeHeadlineCollection</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsOfficeId
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_office_headlines(
    office_id=NwsOfficeId.ARH,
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

**office_id:** `NwsOfficeId` — NWS office ID
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L124-L190">get_products</a>(...) -> TextProductCollection</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_products(
    start="0419",
    end="0419",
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

**location:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Location id
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[Time]` — Start time
    
</dd>
</dl>

<dl>
<dd>

**end:** `typing.Optional[Time]` — End time
    
</dd>
</dl>

<dl>
<dd>

**office:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Issuing office
    
</dd>
</dl>

<dl>
<dd>

**wmoid:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — WMO id code
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Product code
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L192-L216">get_product_locations</a>() -> TextProductLocationCollection</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_product_locations()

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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L218-L242">get_product_types</a>() -> TextProductTypeCollection</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_product_types()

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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L244-L271">get_product</a>(...) -> TextProduct</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_product(
    product_id="productId",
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

**product_id:** `str` — .
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L273-L302">get_products_by_type</a>(...) -> TextProductCollection</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_products_by_type(
    type_id="typeId",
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

**type_id:** `str` — .
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L304-L333">get_locations_by_product_type</a>(...) -> TextProductLocationCollection</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_locations_by_product_type(
    type_id="typeId",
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

**type_id:** `str` — .
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L335-L364">get_product_types_by_location</a>(...) -> TextProductTypeCollection</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_product_types_by_location(
    location_id="locationId",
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

**location_id:** `str` — .
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L366-L401">get_products_by_type_and_location</a>(...) -> TextProductCollection</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_products_by_type_and_location(
    type_id="AFD",
    location_id="LOT",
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

**type_id:** `str` — .
    
</dd>
</dl>

<dl>
<dd>

**location_id:** `str` — .
    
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

## Forecasts
<details><summary><code>client.forecasts.<a href="src/fern/forecasts/client.py#L35-L68">get_forecast_raw</a>(...) -> GridpointGeoJson</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsForecastOfficeId
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.forecasts.get_forecast_raw(
    wfo=NwsForecastOfficeId.AKQ,
    gridpoint="gridpoint",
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

**wfo:** `NwsForecastOfficeId` — Forecast office ID
    
</dd>
</dl>

<dl>
<dd>

**gridpoint:** `str` — Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)
    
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

<details><summary><code>client.forecasts.<a href="src/fern/forecasts/client.py#L70-L117">get_forecast</a>(...) -> GridpointForecastGeoJson</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsForecastOfficeId
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.forecasts.get_forecast(
    wfo=NwsForecastOfficeId.AKQ,
    gridpoint="gridpoint",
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

**wfo:** `NwsForecastOfficeId` — Forecast office ID
    
</dd>
</dl>

<dl>
<dd>

**gridpoint:** `str` — Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)
    
</dd>
</dl>

<dl>
<dd>

**units:** `typing.Optional[GridpointForecastUnits]` — Use US customary or SI (metric) units in textual output
    
</dd>
</dl>

<dl>
<dd>

**feature_flags:** `typing.Optional[typing.List[GetForecastRequestFeatureFlagsItem]]` — Enable future and experimental features (see documentation for more info): * forecast_temperature_qv: Represent temperature as QuantitativeValue * forecast_wind_speed_qv: Represent wind speed as QuantitativeValue
    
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

<details><summary><code>client.forecasts.<a href="src/fern/forecasts/client.py#L119-L166">get_hourly_forecast</a>(...) -> GridpointForecastGeoJson</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsForecastOfficeId
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.forecasts.get_hourly_forecast(
    wfo=NwsForecastOfficeId.AKQ,
    gridpoint="gridpoint",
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

**wfo:** `NwsForecastOfficeId` — Forecast office ID
    
</dd>
</dl>

<dl>
<dd>

**gridpoint:** `str` — Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)
    
</dd>
</dl>

<dl>
<dd>

**units:** `typing.Optional[GridpointForecastUnits]` — Use US customary or SI (metric) units in textual output
    
</dd>
</dl>

<dl>
<dd>

**feature_flags:** `typing.Optional[typing.List[GetHourlyForecastRequestFeatureFlagsItem]]` — Enable future and experimental features (see documentation for more info): * forecast_temperature_qv: Represent temperature as QuantitativeValue * forecast_wind_speed_qv: Represent wind speed as QuantitativeValue
    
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

<details><summary><code>client.forecasts.<a href="src/fern/forecasts/client.py#L168-L195">get_tafs</a>(...) -> typing.Any</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.forecasts.get_tafs(
    station_id="KORD",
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

**station_id:** `str` — Observation station ID
    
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

<details><summary><code>client.forecasts.<a href="src/fern/forecasts/client.py#L197-L237">get_taf</a>(...)</code></summary>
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
import datetime

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.forecasts.get_taf(
    station_id="KORD",
    date=datetime.date.fromisoformat("2025-02-23"),
    time="0419",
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

**station_id:** `str` — Observation station ID
    
</dd>
</dl>

<dl>
<dd>

**date:** `Date` — Date (YYYY-MM-DD format)
    
</dd>
</dl>

<dl>
<dd>

**time:** `Time` — Time (HHMM format). This time is always specified in UTC (Zulu) time.
    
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

<details><summary><code>client.forecasts.<a href="src/fern/forecasts/client.py#L239-L272">get_zone_forecast</a>(...) -> ZoneForecastGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.forecasts.get_zone_forecast(
    type="type",
    zone_id="zoneId",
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

**type:** `str` — Zone type
    
</dd>
</dl>

<dl>
<dd>

**zone_id:** `NwsZoneId` — NWS public zone/county identifier
    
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

## Conditions
<details><summary><code>client.conditions.<a href="src/fern/conditions/client.py#L30-L78">get_observations</a>(...) -> ObservationCollectionGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.conditions.get_observations(
    station_id="KORD",
    start="0419",
    end="0419",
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

**station_id:** `str` — Observation station ID
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[Time]` — Start time
    
</dd>
</dl>

<dl>
<dd>

**end:** `typing.Optional[Time]` — End time
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit
    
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

<details><summary><code>client.conditions.<a href="src/fern/conditions/client.py#L80-L118">get_latest_observation</a>(...) -> ObservationGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.conditions.get_latest_observation(
    station_id="KORD",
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

**station_id:** `str` — Observation station ID
    
</dd>
</dl>

<dl>
<dd>

**require_qc:** `typing.Optional[bool]` — Require QC
    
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

<details><summary><code>client.conditions.<a href="src/fern/conditions/client.py#L120-L157">get_observation</a>(...) -> ObservationGeoJson</code></summary>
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
import datetime

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.conditions.get_observation(
    station_id="KORD",
    timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**station_id:** `str` — Observation station ID
    
</dd>
</dl>

<dl>
<dd>

**timestamp:** `datetime.datetime` — Timestamp of requested observation (YYYY-MM-DDThh:mm:ssZ or YYYY-MM-DDThh:mm:ss+hh:mm)
    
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

<details><summary><code>client.conditions.<a href="src/fern/conditions/client.py#L159-L207">get_zone_observations</a>(...) -> ObservationCollectionGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.conditions.get_zone_observations(
    zone_id="zoneId",
    start="0419",
    end="0419",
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

**zone_id:** `NwsZoneId` — NWS public zone/county identifier
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[Time]` — Start time
    
</dd>
</dl>

<dl>
<dd>

**end:** `typing.Optional[Time]` — End time
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit
    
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

## Metadata
<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L36-L80">get_observation_stations</a>(...) -> ObservationStationCollectionGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.get_observation_stations()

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

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by observation station ID
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]` — Filter by state/marine area code
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Pagination cursor
    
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

<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L82-L111">get_observation_station_info</a>(...) -> ObservationStationGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.get_observation_station_info(
    station_id="KORD",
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

**station_id:** `str` — Observation station ID
    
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

<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L113-L142">get_office_info</a>(...) -> Office</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsOfficeId
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.get_office_info(
    office_id=NwsOfficeId.ARH,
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

**office_id:** `NwsOfficeId` — NWS office ID
    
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

<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L144-L173">get_lat_long_info</a>(...) -> PointGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.get_lat_long_info(
    point="point",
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

**point:** `PointString` — Point (latitude, longitude)
    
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

<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L175-L216">get_zone_info</a>(...) -> ZoneGeoJson</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NwsZoneType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.get_zone_info(
    type=NwsZoneType.LAND,
    zone_id="zoneId",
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

**type:** `NwsZoneType` — Zone type
    
</dd>
</dl>

<dl>
<dd>

**zone_id:** `NwsZoneId` — NWS public zone/county identifier
    
</dd>
</dl>

<dl>
<dd>

**effective:** `typing.Optional[datetime.datetime]` — Effective date/time
    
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

<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L218-L260">get_zone_stations</a>(...) -> ObservationStationCollectionGeoJson</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.get_zone_stations(
    zone_id="zoneId",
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

**zone_id:** `NwsZoneId` — NWS public zone/county identifier
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Pagination cursor
    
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

## Radar
<details><summary><code>client.radar.<a href="src/fern/radar/client.py#L27-L54">get_radar_servers</a>(...) -> typing.Any</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.radar.get_radar_servers()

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

**reporting_host:** `typing.Optional[str]` — Show records from specific reporting host
    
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

<details><summary><code>client.radar.<a href="src/fern/radar/client.py#L56-L94">get_radar_server</a>(...) -> typing.Any</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.radar.get_radar_server(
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

**id:** `str` — Server ID
    
</dd>
</dl>

<dl>
<dd>

**reporting_host:** `typing.Optional[str]` — Show records from specific reporting host
    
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

<details><summary><code>client.radar.<a href="src/fern/radar/client.py#L96-L136">get_radar_stations</a>(...) -> typing.Any</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.radar.get_radar_stations()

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

**station_type:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Limit results to a specific station type or types
    
</dd>
</dl>

<dl>
<dd>

**reporting_host:** `typing.Optional[str]` — Show records from specific reporting host
    
</dd>
</dl>

<dl>
<dd>

**host:** `typing.Optional[str]` — Show latency info from specific LDM host
    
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

<details><summary><code>client.radar.<a href="src/fern/radar/client.py#L138-L180">get_radar_station_info</a>(...) -> typing.Any</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.radar.get_radar_station_info(
    station_id="stationId",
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

**station_id:** `str` — Radar station ID
    
</dd>
</dl>

<dl>
<dd>

**reporting_host:** `typing.Optional[str]` — Show RDA and latency info from specific reporting host
    
</dd>
</dl>

<dl>
<dd>

**host:** `typing.Optional[str]` — Show latency info from specific LDM host
    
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

<details><summary><code>client.radar.<a href="src/fern/radar/client.py#L182-L211">get_radar_station_alarms</a>(...) -> typing.Any</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.radar.get_radar_station_alarms(
    station_id="stationId",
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

**station_id:** `str` — Radar station ID
    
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

<details><summary><code>client.radar.<a href="src/fern/radar/client.py#L213-L291">get_radar_station_queue</a>(...) -> typing.Any</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.radar.get_radar_station_queue(
    host="host",
    arrived="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
    created="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
    published="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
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

**host:** `str` — LDM host
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit
    
</dd>
</dl>

<dl>
<dd>

**arrived:** `typing.Optional[Iso8601IntervalTwo]` — Range for arrival time
    
</dd>
</dl>

<dl>
<dd>

**created:** `typing.Optional[Iso8601IntervalTwo]` — Range for creation time
    
</dd>
</dl>

<dl>
<dd>

**published:** `typing.Optional[Iso8601IntervalTwo]` — Range for publish time
    
</dd>
</dl>

<dl>
<dd>

**station:** `typing.Optional[str]` — Station identifier
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` — Record type
    
</dd>
</dl>

<dl>
<dd>

**feed:** `typing.Optional[str]` — Originating product feed
    
</dd>
</dl>

<dl>
<dd>

**resolution:** `typing.Optional[int]` — Resolution version
    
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

<details><summary><code>client.radar.<a href="src/fern/radar/client.py#L293-L337">get_radar_profiler_info</a>(...) -> typing.Any</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.radar.get_radar_profiler_info(
    station_id="stationId",
    time="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
    interval="P2DT12H",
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

**station_id:** `str` — Profiler station ID
    
</dd>
</dl>

<dl>
<dd>

**time:** `typing.Optional[Iso8601IntervalTwo]` — Time interval
    
</dd>
</dl>

<dl>
<dd>

**interval:** `typing.Optional[Iso8601Duration]` — Averaging interval
    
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

