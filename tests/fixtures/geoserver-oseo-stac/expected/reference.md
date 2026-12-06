# Reference
## Capabilities
<details><summary><code>client.capabilities.<a href="src/fern/capabilities/client.py#L31-L69">get_landing_page</a>(...) -> LandingPage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The landing page provides links to the API definition, the conformance
statements and to the feature collections in this dataset.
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

client.capabilities.get_landing_page()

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

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

<details><summary><code>client.capabilities.<a href="src/fern/capabilities/client.py#L71-L109">get_conformance_declaration</a>(...) -> ConfClasses</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A list of all conformance classes specified in a standard that the
server conforms to.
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

client.capabilities.get_conformance_declaration()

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

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

<details><summary><code>client.capabilities.<a href="src/fern/capabilities/client.py#L111-L143">get_filter_capabilities</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A list of supported filters and functions.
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

client.capabilities.get_filter_capabilities()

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

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

<details><summary><code>client.capabilities.<a href="src/fern/capabilities/client.py#L145-L175">get_search_queryables</a>(...) -> Queryables</code></summary>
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

client.capabilities.get_search_queryables()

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

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

<details><summary><code>client.capabilities.<a href="src/fern/capabilities/client.py#L177-L207">get_search_sortables</a>(...) -> Sortables</code></summary>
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

client.capabilities.get_search_sortables()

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

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

<details><summary><code>client.capabilities.<a href="src/fern/capabilities/client.py#L209-L251">get_collections</a>(...) -> Collections</code></summary>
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

client.capabilities.get_collections()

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

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

<details><summary><code>client.capabilities.<a href="src/fern/capabilities/client.py#L253-L300">describe_collection</a>(...) -> Collection</code></summary>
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

client.capabilities.describe_collection(
    collection_id="collectionId",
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

**collection_id:** `str` — local identifier of a collection
    
</dd>
</dl>

<dl>
<dd>

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

<details><summary><code>client.capabilities.<a href="src/fern/capabilities/client.py#L302-L338">get_queryables</a>(...) -> Queryables</code></summary>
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

client.capabilities.get_queryables(
    collection_id="collectionId",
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

**collection_id:** `str` — local identifier of a collection
    
</dd>
</dl>

<dl>
<dd>

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

<details><summary><code>client.capabilities.<a href="src/fern/capabilities/client.py#L340-L376">get_sortables</a>(...) -> Sortables</code></summary>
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

client.capabilities.get_sortables(
    collection_id="collectionId",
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

**collection_id:** `str` — local identifier of a collection
    
</dd>
</dl>

<dl>
<dd>

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

## Data
<details><summary><code>client.data.<a href="src/fern/data/client.py#L28-L173">get_features</a>(...) -> FeatureCollectionGeoJson</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch features of the feature collection with id `collectionId`.

Every feature in a dataset belongs to a collection. A dataset may
consist of multiple feature collections. A feature collection is often a
collection of features of a similar type, based on a common schema.

Use content negotiation to request HTML or GeoJSON.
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

client.data.get_features(
    collection_id="collectionId",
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

**collection_id:** `str` — local identifier of a collection
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

The optional limit parameter limits the number of items that are presented in the response document.

Only items are counted that are on the first level of the collection in the response document.
Nested objects contained within the explicitly requested items shall not be counted.

Minimum = 1. Maximum = 10000. Default = 10.
    
</dd>
</dl>

<dl>
<dd>

**bbox:** `typing.Optional[typing.Union[float, typing.Sequence[float]]]` 

Only features that have a geometry that intersects the bounding box are selected.
The bounding box is provided as four or six numbers, depending on whether the
coordinate reference system includes a vertical axis (height or depth):

* Lower left corner, coordinate axis 1
* Lower left corner, coordinate axis 2
* Minimum value, coordinate axis 3 (optional)
* Upper right corner, coordinate axis 1
* Upper right corner, coordinate axis 2
* Maximum value, coordinate axis 3 (optional)

The coordinate reference system of the values is WGS 84 longitude/latitude
(http://www.opengis.net/def/crs/OGC/1.3/CRS84) unless a different coordinate
reference system is specified in the parameter `bbox-crs`.

For WGS 84 longitude/latitude the values are in most cases the sequence of
minimum longitude, minimum latitude, maximum longitude and maximum latitude.
However, in cases where the box spans the antimeridian the first value
(west-most box edge) is larger than the third value (east-most box edge).

If the vertical axis is included, the third and the sixth number are
the bottom and the top of the 3-dimensional bounding box.

If a feature has multiple spatial geometry properties, it is the decision of the
server whether only a single spatial geometry property is used to determine
the extent or all relevant geometries.
    
</dd>
</dl>

<dl>
<dd>

**datetime:** `typing.Optional[str]` 

Either a date-time or an interval, open or closed. Date and time expressions
adhere to RFC 3339. Open intervals are expressed using double-dots.

Examples:

* A date-time: "2018-02-12T23:20:50Z"
* A closed interval: "2018-02-12T00:00:00Z/2018-03-18T12:31:12Z"
* Open intervals: "2018-02-12T00:00:00Z/.." or "../2018-03-18T12:31:12Z"

Only features that have a temporal property that intersects the value of
`datetime` are selected.

If a feature has multiple temporal properties, it is the decision of the
server whether only a single temporal property is used to determine
the extent or all relevant temporal properties.
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Defines a filter that will be applied on items, only items matching the filter will be returned
    
</dd>
</dl>

<dl>
<dd>

**filter_lang:** `typing.Optional[GetFeaturesRequestFilterLang]` — Filter encoding used in the filter parameter
    
</dd>
</dl>

<dl>
<dd>

**sortby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**crs:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bbox_crs:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

<details><summary><code>client.data.<a href="src/fern/data/client.py#L175-L225">get_feature</a>(...) -> FeatureGeoJson</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch the feature with id `featureId` in the feature collection
with id `collectionId`.

Use content negotiation to request HTML or GeoJSON.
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

client.data.get_feature(
    collection_id="collectionId",
    feature_id="featureId",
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

**collection_id:** `str` — local identifier of a collection
    
</dd>
</dl>

<dl>
<dd>

**feature_id:** `str` — local identifier of a feature
    
</dd>
</dl>

<dl>
<dd>

**crs:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**other_parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` — Allows unrecognized parameters to be added in the query string without getting a 400 back (e.g., cache busters)
    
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

## Stac
<details><summary><code>client.stac.<a href="src/fern/stac/client.py#L38-L163">get_search_stac</a>(...) -> ItemCollection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve Items matching filters. Intended as a shorthand API for simple
queries.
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

client.stac.get_search_stac(
    sortby="+id,-properties.eo:cloud_cover",
    fields="id,type,-geometry,bbox,properties,-links,-assets",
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

**bbox:** `typing.Optional[typing.Union[float, typing.Sequence[float]]]` 

Only features that have a geometry that intersects the bounding box are selected.
The bounding box is provided as four or six numbers, depending on
whether the coordinate reference system includes a vertical axis (height
or depth):

* Lower left corner, coordinate axis 1
* Lower left corner, coordinate axis 2
* Minimum value, coordinate axis 3 (optional)
* Upper right corner, coordinate axis 1
* Upper right corner, coordinate axis 2
* Maximum value, coordinate axis 3 (optional)

The coordinate reference system of the values is WGS 84
longitude/latitude (http://www.opengis.net/def/crs/OGC/1.3/CRS84).

For WGS 84 longitude/latitude the values are in most cases the sequence
of minimum longitude, minimum latitude, maximum longitude and maximum
latitude. However, in cases where the box spans the antimeridian the
first value (west-most box edge) is larger than the third value
(east-most box edge).

If the vertical axis is included, the third and the sixth number are
the bottom and the top of the 3-dimensional bounding box.

If a feature has multiple spatial geometry properties, it is the
decision of the server whether only a single spatial geometry property
is used to determine the extent or all relevant geometries.

Example: The bounding box of the New Zealand Exclusive Economic Zone in
WGS 84 (from 160.6°E to 170°W and from 55.95°S to 25.89°S) would be
represented in JSON as `[160.6, -55.95, -170, -25.89]` and in a query as
`bbox=160.6,-55.95,-170,-25.89`.
    
</dd>
</dl>

<dl>
<dd>

**datetime:** `typing.Optional[str]` 

Either a date-time or an interval, open or closed. Date and time expressions
adhere to RFC 3339. Open intervals are expressed using double-dots.

Examples:

* A date-time: "2018-02-12T23:20:50Z"
* A closed interval: "2018-02-12T00:00:00Z/2018-03-18T12:31:12Z"
* Open intervals: "2018-02-12T00:00:00Z/.." or "../2018-03-18T12:31:12Z"

Only features that have a temporal property that intersects the value of
`datetime` are selected.

If a feature has multiple temporal properties, it is the decision of the
server whether only a single temporal property is used to determine
the extent or all relevant temporal properties.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

The optional limit parameter limits the number of items that are presented in the response document.

Only items are counted that are on the first level of the collection in the response document.
Nested objects contained within the explicitly requested items shall not be counted.

Minimum = 1. Maximum = 10000. Default = 10.
    
</dd>
</dl>

<dl>
<dd>

**ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Array of Item ids to return. All other filter parameters that further
restrict the number of search results are ignored
    
</dd>
</dl>

<dl>
<dd>

**collections:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Array of Collection IDs to include in the search for items.
Only Items in one of the provided Collections will be searched
    
</dd>
</dl>

<dl>
<dd>

**sortby:** `typing.Optional[str]` 

An array of property names, prefixed by either "+" for ascending or
"-" for descending. If no prefix is provided, "+" is assumed.
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Determines the shape of the features in the response
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — query for properties in items. Use the JSON form of the queryFilter in POST.
    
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

<details><summary><code>client.stac.<a href="src/fern/stac/client.py#L165-L235">post_search_stac</a>(...) -> ItemCollection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

retrieve items matching filters. Intended as the standard, full-featured
query API.

This method is mandatory to implement if `GET /search` is implemented.
If this endpoint is implemented on a server, it is required to add a
link referring to this endpoint with `rel` set to `search` and `method`
set to `POST` to the `links` array in `GET /`.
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

client.stac.post_search_stac()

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

**bbox:** `typing.Optional[Bbox]` 
    
</dd>
</dl>

<dl>
<dd>

**datetime:** `typing.Optional[DatetimeInterval]` 
    
</dd>
</dl>

<dl>
<dd>

**intersects:** `typing.Optional[GeometryGeoJson]` 
    
</dd>
</dl>

<dl>
<dd>

**collections:** `typing.Optional[CollectionsArray]` 
    
</dd>
</dl>

<dl>
<dd>

**ids:** `typing.Optional[Ids]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` 
    
</dd>
</dl>

<dl>
<dd>

**sortby:** `typing.Optional[Sortby]` 
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[Fields]` 
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[Query]` 
    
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

