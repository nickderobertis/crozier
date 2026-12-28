# Reference
## Health
<details><summary><code>client.health.<a href="src/fern/health/client.py#L27-L49">get_health</a>() -> Health</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reports API and database status. Returns 503 when the database is unreachable.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.health.get_health()

```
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

<details><summary><code>client.health.<a href="src/fern/health/client.py#L51-L73">get_health_live</a>() -> GetHealthLiveResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reports only that the process is up. Does not query the database, so it stays cheap to poll and won't wake a suspended Neon compute -- used as Railway's healthcheck path.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.health.get_health_live()

```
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

<details><summary><code>client.health.<a href="src/fern/health/client.py#L75-L99">get_docs_openapi_json</a>() -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns this OpenAPI document as raw JSON, for tooling and agents that need a fetchable spec URL instead of the rendered Swagger UI at /docs.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.health.get_docs_openapi_json()

```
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

## Movies
<details><summary><code>client.movies.<a href="src/fern/movies/client.py#L27-L110">get_api_v1movies</a>(...) -> GetApiV1MoviesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all movies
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.movies.get_api_v1movies(
    page=1,
    limit=10,
    columns="title,release_date,phase",
    order="chronology,DESC;title,ASC",
    filter="title=Iron;phase=1",
    studio="FOX",
    continuity="MCU",
    multiverse_designation="Earth-616",
    is_mcu=True,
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

**page:** `typing.Optional[int]` — Page number. Defaults to 1. Supplied values must be positive integers.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.
    
</dd>
</dl>

<dl>
<dd>

**columns:** `typing.Optional[str]` — Comma-separated movie properties to be returned. unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[str]` — Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**studio:** `typing.Optional[str]` — Filter by production studio (e.g., Marvel Studios, FOX, Sony)
    
</dd>
</dl>

<dl>
<dd>

**continuity:** `typing.Optional[str]` — Filter by continuity/universe (e.g., MCU, FOX X-Men Universe)
    
</dd>
</dl>

<dl>
<dd>

**multiverse_designation:** `typing.Optional[str]` — Filter by multiverse Earth designation (e.g., Earth-616, Earth-838)
    
</dd>
</dl>

<dl>
<dd>

**is_mcu:** `typing.Optional[bool]` — Filter for MCU content only
    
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

<details><summary><code>client.movies.<a href="src/fern/movies/client.py#L112-L141">get_api_v1movies_movie_id</a>(...) -> Movie</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List a movie by ID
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.movies.get_api_v1movies_movie_id(
    movie_id=1,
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

**movie_id:** `int` — Movie ID
    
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

## TvShows
<details><summary><code>client.tv_shows.<a href="src/fern/tv_shows/client.py#L27-L110">get_api_v1tvshows</a>(...) -> GetApiV1TvshowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all tv shows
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.tv_shows.get_api_v1tvshows(
    page=1,
    limit=10,
    columns="title,release_date,phase",
    order="release_date,DESC;title,ASC",
    filter="title=Wanda;phase=4",
    studio="Marvel Studios",
    continuity="MCU",
    multiverse_designation="Earth-616",
    is_mcu=True,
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

**page:** `typing.Optional[int]` — Page number. Defaults to 1. Supplied values must be positive integers.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.
    
</dd>
</dl>

<dl>
<dd>

**columns:** `typing.Optional[str]` — Comma-separated TV show properties to be returned. unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[str]` — Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**studio:** `typing.Optional[str]` — Filter by production studio (e.g., Marvel Studios, FOX, Sony)
    
</dd>
</dl>

<dl>
<dd>

**continuity:** `typing.Optional[str]` — Filter by continuity/universe (e.g., MCU, FOX X-Men Universe)
    
</dd>
</dl>

<dl>
<dd>

**multiverse_designation:** `typing.Optional[str]` — Filter by multiverse Earth designation (e.g., Earth-616, Earth-838)
    
</dd>
</dl>

<dl>
<dd>

**is_mcu:** `typing.Optional[bool]` — Filter for MCU content only
    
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

<details><summary><code>client.tv_shows.<a href="src/fern/tv_shows/client.py#L112-L141">get_api_v1tvshows_tvshow_id</a>(...) -> TvShow</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List a tv show by ID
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.tv_shows.get_api_v1tvshows_tvshow_id(
    tvshow_id=1,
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

**tvshow_id:** `int` — TV Show ID
    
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

## Characters
<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L35-L106">get_api_v1characters</a>(...) -> GetApiV1CharactersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all characters across the multiverse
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.characters.get_api_v1characters(
    page=1,
    limit=10,
    columns="name,alias,continuity",
    order="name,ASC;continuity,DESC",
    filter="name=Iron Man;continuity=MCU",
    continuity="MCU",
    multiverse_designation="Earth-616",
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

**page:** `typing.Optional[int]` — Page number. Defaults to 1. Supplied values must be positive integers.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.
    
</dd>
</dl>

<dl>
<dd>

**columns:** `typing.Optional[str]` — Comma-separated character properties to be returned. unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[str]` — Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**continuity:** `typing.Optional[str]` — Filter by continuity/universe (e.g., MCU, FOX X-Men Universe)
    
</dd>
</dl>

<dl>
<dd>

**multiverse_designation:** `typing.Optional[str]` — Filter by multiverse Earth designation (e.g., Earth-616, Earth-838)
    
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L108-L137">get_api_v1characters_character_id</a>(...) -> Character</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a character by ID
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.characters.get_api_v1characters_character_id(
    character_id=1,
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

**character_id:** `int` — Character ID
    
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L139-L168">get_api_v1characters_movie_movie_id</a>(...) -> typing.List[GetApiV1CharactersMovieMovieIdResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all characters that appear in a specific movie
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.characters.get_api_v1characters_movie_movie_id(
    movie_id=1,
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

**movie_id:** `int` — Movie ID
    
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L170-L199">get_api_v1characters_tvshow_tvshow_id</a>(...) -> typing.List[GetApiV1CharactersTvshowTvshowIdResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all characters that appear in a specific TV show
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.characters.get_api_v1characters_tvshow_tvshow_id(
    tvshow_id=1,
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

**tvshow_id:** `int` — TV Show ID
    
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L201-L232">get_api_v1characters_character_id_movies</a>(...) -> typing.List[GetApiV1CharactersCharacterIdMoviesResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all movies a specific character appears in, with the role type of each appearance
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.characters.get_api_v1characters_character_id_movies(
    character_id=1,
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

**character_id:** `int` — Character ID
    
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L234-L265">get_api_v1characters_character_id_tvshows</a>(...) -> typing.List[GetApiV1CharactersCharacterIdTvshowsResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all TV shows a specific character appears in, with the role type of each appearance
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.characters.get_api_v1characters_character_id_tvshows(
    character_id=1,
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

**character_id:** `int` — Character ID
    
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

## People
<details><summary><code>client.people.<a href="src/fern/people/client.py#L29-L83">get_api_v1people</a>(...) -> GetApiV1PeopleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all people (actors and directors) normalized out of the played_by/directed_by fields on characters, movies, and TV shows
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.people.get_api_v1people(
    page=1,
    limit=10,
    columns="name",
    order="name,ASC",
    filter="name=Robert Downey Jr.",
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

**page:** `typing.Optional[int]` — Page number. Defaults to 1. Supplied values must be positive integers.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.
    
</dd>
</dl>

<dl>
<dd>

**columns:** `typing.Optional[str]` — Comma-separated person properties to be returned. unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[str]` — Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L85-L114">get_api_v1people_person_id</a>(...) -> Person</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a person by ID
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.people.get_api_v1people_person_id(
    person_id=1,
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

**person_id:** `int` — Person ID
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L116-L145">get_api_v1people_person_id_characters</a>(...) -> typing.List[GetApiV1PeoplePersonIdCharactersResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get every character a person has played, in the order they appear in the character's played_by field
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.people.get_api_v1people_person_id_characters(
    person_id=1,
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

**person_id:** `int` — Person ID
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L147-L176">get_api_v1people_person_id_titles</a>(...) -> typing.List[GetApiV1PeoplePersonIdTitlesResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get every movie and TV show a person directed, merged and sorted by release date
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.people.get_api_v1people_person_id_titles(
    person_id=1,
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

**person_id:** `int` — Person ID
    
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

## PostCreditScenes
<details><summary><code>client.post_credit_scenes.<a href="src/fern/post_credit_scenes/client.py#L27-L81">get_api_v1post_credit_scenes</a>(...) -> GetApiV1PostCreditScenesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List structured post- and mid-credits scenes across movies and TV shows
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.post_credit_scenes.get_api_v1post_credit_scenes(
    page=1,
    limit=10,
    columns="description",
    order="movie_id,ASC",
    filter="movie_id=1",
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

**page:** `typing.Optional[int]` — Page number. Defaults to 1. Supplied values must be positive integers.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.
    
</dd>
</dl>

<dl>
<dd>

**columns:** `typing.Optional[str]` — Comma-separated post-credit scene properties to be returned. unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[str]` — Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400
    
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

<details><summary><code>client.post_credit_scenes.<a href="src/fern/post_credit_scenes/client.py#L83-L114">get_api_v1post_credit_scenes_post_credit_scene_id</a>(...) -> PostCreditScene</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a post-credit scene by ID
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.post_credit_scenes.get_api_v1post_credit_scenes_post_credit_scene_id(
    post_credit_scene_id=1,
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

**post_credit_scene_id:** `int` — Post-credit scene ID
    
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

<details><summary><code>client.post_credit_scenes.<a href="src/fern/post_credit_scenes/client.py#L116-L147">get_api_v1post_credit_scenes_movie_movie_id</a>(...) -> typing.List[PostCreditScene]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get every post- and mid-credits scene belonging to a movie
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.post_credit_scenes.get_api_v1post_credit_scenes_movie_movie_id(
    movie_id=1,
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

**movie_id:** `int` — Movie ID
    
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

<details><summary><code>client.post_credit_scenes.<a href="src/fern/post_credit_scenes/client.py#L149-L180">get_api_v1post_credit_scenes_tvshow_tvshow_id</a>(...) -> typing.List[PostCreditScene]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get every post- and mid-credits scene belonging to a TV show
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.post_credit_scenes.get_api_v1post_credit_scenes_tvshow_tvshow_id(
    tvshow_id=1,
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

**tvshow_id:** `int` — TV show ID
    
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

## Timeline
<details><summary><code>client.timeline.<a href="src/fern/timeline/client.py#L26-L55">get_api_v1timeline</a>(...) -> typing.List[TimelineContinuity]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get chronological timeline of movies and TV shows across different universes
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.timeline.get_api_v1timeline(
    multiverse="Earth-616",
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

**multiverse:** `typing.Optional[str]` — Filter by specific multiverse designation (e.g., Earth-616, Earth-838)
    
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

## Upcoming
<details><summary><code>client.upcoming.<a href="src/fern/upcoming/client.py#L27-L91">get_api_v1upcoming</a>(...) -> GetApiV1UpcomingResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Titles whose release_date is strictly in the future, movies and TV shows merged into one list sorted by release_date ascending. Titles with no announced release_date (e.g. Blade, Ghost Rider, Your Friendly Neighborhood Spider-Man) are excluded — they remain reachable via /movies and /tvshows.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.upcoming.get_api_v1upcoming(
    page=1,
    limit=10,
    continuity="MCU",
    multiverse_designation="Earth-616",
    is_mcu=True,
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

**page:** `typing.Optional[int]` — Page number. Defaults to 1. Supplied values must be positive integers.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[GetApiV1UpcomingRequestType]` — Filter by content type
    
</dd>
</dl>

<dl>
<dd>

**continuity:** `typing.Optional[str]` — Filter by continuity/universe (e.g., MCU, FOX X-Men Universe)
    
</dd>
</dl>

<dl>
<dd>

**multiverse_designation:** `typing.Optional[str]` — Filter by multiverse Earth designation (e.g., Earth-616, Earth-838)
    
</dd>
</dl>

<dl>
<dd>

**is_mcu:** `typing.Optional[bool]` — Filter for MCU content only
    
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

## Titles
<details><summary><code>client.titles.<a href="src/fern/titles/client.py#L27-L115">get_api_v1titles</a>(...) -> GetApiV1TitlesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Movies and TV shows merged into one paged, filterable collection, joined in Postgres via UNION ALL. Unlike /upcoming, undated announced titles (e.g. Blade) are included, sorted last under the default release_date ascending order.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.titles.get_api_v1titles(
    page=1,
    limit=10,
    columns="title,release_date,phase",
    order="release_date,ASC",
    filter="title=Iron;phase=1",
    studio="FOX",
    continuity="MCU",
    multiverse_designation="Earth-616",
    is_mcu=True,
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

**page:** `typing.Optional[int]` — Page number. Defaults to 1. Supplied values must be positive integers.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.
    
</dd>
</dl>

<dl>
<dd>

**columns:** `typing.Optional[str]` — Comma-separated title properties to be returned. unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[str]` — Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400. Defaults to release_date,ASC with undated titles sorted last.
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[GetApiV1TitlesRequestType]` — Filter by content type
    
</dd>
</dl>

<dl>
<dd>

**studio:** `typing.Optional[str]` — Filter by production studio (e.g., Marvel Studios, FOX, Sony)
    
</dd>
</dl>

<dl>
<dd>

**continuity:** `typing.Optional[str]` — Filter by continuity/universe (e.g., MCU, FOX X-Men Universe)
    
</dd>
</dl>

<dl>
<dd>

**multiverse_designation:** `typing.Optional[str]` — Filter by multiverse Earth designation (e.g., Earth-616, Earth-838)
    
</dd>
</dl>

<dl>
<dd>

**is_mcu:** `typing.Optional[bool]` — Filter for MCU content only
    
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

## Stats
<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L26-L48">get_api_v1stats</a>() -> Stats</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Aggregate counts of the catalogue: movies, tvshows, characters, people, titles (movies + tvshows), continuities and designations. continuities is the distinct count over movies + tvshows only. designations is the distinct count over movies + tvshows + characters — Earth-838 exists only on characters (the Doctor Strange in the Multiverse of Madness Illuminati), so titles alone would undercount it.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.stats.get_api_v1stats()

```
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

## Search
<details><summary><code>client.search.<a href="src/fern/search/client.py#L27-L74">search_across_movies_tvshows_characters_and_people</a>(...) -> GetApiV1SearchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unified search over movies, tvshows, characters (name and alias), and people, ranked in Postgres by pg_trgm similarity() (typo-tolerant) then by title/name. Each hit carries the same full presented record and _links as its own resource endpoint, tagged with a type discriminator.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.search.search_across_movies_tvshows_characters_and_people(
    q="Iron Man",
    limit=10,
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

**q:** `str` — Search text. Required.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[GetApiV1SearchRequestType]` — Narrow to a single content type. Defaults to searching all four.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number for pagination
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Limit of items to return. Defaults to 10; values above 100 are capped at 100.
    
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

