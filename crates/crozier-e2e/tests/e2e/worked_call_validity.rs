//! Worked calls whose request the operation's complete schema accepts, where
//! the certified pair's call (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) sends
//! one it rejects: crozier#1079, #1089, #1091, #1092 and #1093. Each journey
//! writes one small document for its shape, builds the pair's side as
//! crozier's own SDK carrying exactly the lines the pair writes there, and runs
//! `crozier compare` over the two as a migrating user does: the comparison
//! passes only because the catalogued departure explains every such line, and
//! an unrelated difference in the same file still mismatches. Each journey's
//! `sdk_env_` twin sends every documented call through the generated SDK and
//! validates the request against the whole schema, with no known-rejection
//! pin. Unix only: on Windows crozier runs no reference command
//! (`compare_on_windows_runs_no_reference_command`).

#![cfg(unix)]

use crate::gap_ledger_departures_c2::{assert_unrelated_difference_reported, compare, edit, Edit};

/// `compare` passes, naming `id` among the departures applied.
fn assert_departure(spec: &str, edits: &[Edit], id: &str) {
    let (code, said) = compare(spec, edits);
    assert_eq!(code, Some(0), "{said}");
    assert!(said.contains(id), "{id} not applied:\n{said}");
}

/// The edits of `edits`, again: each journey compares twice.
fn again(edits: &[Edit]) -> Vec<Edit> {
    edits
        .iter()
        .map(|Edit { file, from, to }| edit(file, from, to))
        .collect()
}

/// `summarize_colonies` answers `text/plain` and requires the query array
/// `castes`, declaring no example: the pair's calls leave it out (#1091).
const REQUIRED_QUERY_ARRAY: &str = "\
openapi: 3.0.3
info: {title: Hive, version: \"1\"}
paths:
  /colonies/summary:
    get:
      operationId: summarize_colonies
      tags: [colonies]
      parameters:
        - name: castes
          in: query
          required: true
          schema: {type: array, items: {type: string}}
        - name: region
          in: query
          required: true
          schema: {type: string}
      responses:
        '200':
          description: ok
          content:
            text/plain:
              schema: {type: string}
";

#[test]
fn a_required_query_array_is_passed_in_every_worked_call() {
    let client = "src/fern/colonies/client.py";
    let edits = [
        edit(
            "README.md",
            "    castes=[\n        \"castes\"\n    ],\n",
            "",
        ),
        edit(
            "README.md",
            "        castes=[\n            \"castes\"\n        ],\n",
            "",
        ),
        edit(
            "reference.md",
            "    castes=[\n        \"castes\"\n    ],\n",
            "",
        ),
        edit("reference.md", "client.py#L25-L60", "client.py#L25-L59"),
        edit(client, "\n            castes=[\"castes\"],\n", "\n"),
        edit(client, "\n                castes=[\"castes\"],\n", "\n"),
    ];
    assert_departure(REQUIRED_QUERY_ARRAY, &edits, "required-query-array-example");
    assert_unrelated_difference_reported(
        REQUIRED_QUERY_ARRAY,
        &again(&edits),
        edit(
            client,
            "            region=\"region\",\n",
            "            region=\"elsewhere\",\n",
        ),
    );
}

/// `rows` and `trays` are required query arrays of nullable items: the
/// pair's docstrings pass them empty, which sends neither (#1091). The pair
/// documents them by its nullable-items type, the same departure's.
const NULLABLE_ITEM_QUERY_ARRAY: &str = include_str!(
    "../../../../docs/fern-measurements/parameter-lowering/query-nullable-30/openapi.yml"
);

#[test]
fn a_required_query_array_of_nullable_items_is_passed_an_item_in_docstrings() {
    let client = "src/fern/beds/client.py";
    let edits = [
        edit(client, "rows=[1],\n", "rows=[],\n"),
        edit(client, "trays=[\"trays\"],\n", "trays=[],\n"),
        edit(
            "reference.md",
            "**rows:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]`",
            "**rows:** `typing.Optional[typing.Union[typing.Optional[int], typing.Sequence[typing.Optional[int]]]]`",
        ),
        edit(
            "reference.md",
            "**trays:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]`",
            "**trays:** `typing.Optional[typing.Union[typing.Optional[str], typing.Sequence[typing.Optional[str]]]]`",
        ),
    ];
    assert_departure(NULLABLE_ITEM_QUERY_ARRAY, &edits, "nullable-items-docs");
    assert_unrelated_difference_reported(
        NULLABLE_ITEM_QUERY_ARRAY,
        &again(&edits),
        edit(
            client,
            "Request-specific configuration.",
            "Request-level configuration.",
        ),
    );
}

/// `probeParam` is a `simple`-style path parameter over the object
/// `ProbeParam`: the pair's docstrings pass it the string `"probeParam"`
/// (#1093).
const OBJECT_PATH_PARAMETER: &str = "\
openapi: 3.0.3
info: {title: Probe, version: \"1\"}
paths:
  /probe/{probeParam}:
    get:
      operationId: probe
      tags: [probe]
      parameters:
        - {name: probeParam, in: path, required: true, style: simple, schema: {$ref: '#/components/schemas/ProbeParam'}}
        - {name: region, in: query, required: true, schema: {type: string}}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: array, items: {type: string}}
components:
  schemas:
    ProbeParam: {title: ProbeParam, type: object, properties: {role: {type: string}, level: {type: integer}}, required: [role]}
";

#[test]
fn an_object_path_parameter_is_constructed_in_docstrings() {
    let client = "src/fern/client.py";
    let edits = [
        edit(client, "from fern import FernApi, ProbeParam\n", "from fern import FernApi\n"),
        edit(client, "from fern import AsyncFernApi, ProbeParam\n", "from fern import AsyncFernApi\n"),
        edit(
            client,
            "            probe_param=ProbeParam(\n                role=\"string\",\n            ),\n",
            "            probe_param=\"probeParam\",\n",
        ),
        edit(
            client,
            "                probe_param=ProbeParam(\n                    role=\"string\",\n                ),\n",
            "                probe_param=\"probeParam\",\n",
        ),
        edit("reference.md", "client.py#L97-L130", "client.py#L97-L128"),
    ];
    assert_departure(
        OBJECT_PATH_PARAMETER,
        &edits,
        "object-path-parameter-docstring-example",
    );
    assert_unrelated_difference_reported(
        OBJECT_PATH_PARAMETER,
        &again(&edits),
        edit(
            client,
            "            region=\"region\",\n",
            "            region=\"elsewhere\",\n",
        ),
    );
}

/// `ProbeParam` requires a datetime, so the model the docstrings construct also
/// imports `datetime`: in the async example beside `asyncio`, whose blank line
/// stays in the pair's, as the byte-match ledger's `e69dca9a046e` and
/// `30d1f6be63dd` have it.
const DATETIME_OBJECT_PATH_PARAMETER: &str = "\
openapi: 3.0.3
info: {title: Probe, version: \"1\"}
paths:
  /probe/{probeParam}:
    get:
      operationId: probe
      tags: [probe]
      parameters:
        - {name: probeParam, in: path, required: true, style: simple, schema: {$ref: '#/components/schemas/ProbeParam'}}
        - {name: region, in: query, required: true, schema: {type: string}}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: array, items: {type: string}}
components:
  schemas:
    ProbeParam: {title: ProbeParam, type: object, properties: {role: {type: string}, seenAt: {type: string, format: date-time}}, required: [role, seenAt]}
";

#[test]
fn an_object_path_parameter_holding_a_datetime_is_constructed_in_docstrings() {
    let client = "src/fern/client.py";
    let edits = [
        edit(
            client,
            "        import datetime\n\n        from fern import FernApi, ProbeParam\n",
            "        from fern import FernApi\n",
        ),
        edit(
            client,
            "        import asyncio\n        import datetime\n\n        from fern import AsyncFernApi, ProbeParam\n",
            "        import asyncio\n\n        from fern import AsyncFernApi\n",
        ),
        edit(
            client,
            "            probe_param=ProbeParam(\n                role=\"string\",\n                \
             seen_at=datetime.datetime.fromisoformat(\n                    \
             \"2024-01-15 09:30:00+00:00\",\n                ),\n            ),\n",
            "            probe_param=\"probeParam\",\n",
        ),
        edit(
            client,
            "                probe_param=ProbeParam(\n                    role=\"string\",\n                    \
             seen_at=datetime.datetime.fromisoformat(\n                        \
             \"2024-01-15 09:30:00+00:00\",\n                    ),\n                ),\n",
            "                probe_param=\"probeParam\",\n",
        ),
        edit("reference.md", "client.py#L97-L135", "client.py#L97-L128"),
    ];
    assert_departure(
        DATETIME_OBJECT_PATH_PARAMETER,
        &edits,
        "object-path-parameter-docstring-example",
    );
    assert_unrelated_difference_reported(
        DATETIME_OBJECT_PATH_PARAMETER,
        &again(&edits),
        edit(
            client,
            "                region=\"region\",\n",
            "                region=\"elsewhere\",\n",
        ),
    );
}

/// `ProbeParam` states no `type` of its own: it is an object through its
/// `allOf`, as `30d1f6be63dd`'s `CompositeEntity` is.
const ALL_OF_OBJECT_PATH_PARAMETER: &str = "\
openapi: 3.0.3
info: {title: Probe, version: \"1\"}
paths:
  /probe/{probeParam}:
    get:
      operationId: probe
      tags: [probe]
      parameters:
        - {name: probeParam, in: path, required: true, style: simple, schema: {$ref: '#/components/schemas/ProbeParam'}}
        - {name: region, in: query, required: true, schema: {type: string}}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: array, items: {type: string}}
components:
  schemas:
    ProbeParam: {title: ProbeParam, allOf: [{$ref: '#/components/schemas/Role'}, {type: object, properties: {level: {type: integer}}, required: [level]}]}
    Role: {title: Role, type: object, properties: {role: {type: string}}, required: [role]}
";

#[test]
fn an_object_path_parameter_composed_through_all_of_is_constructed_in_docstrings() {
    let client = "src/fern/client.py";
    let edits = [
        edit(client, "from fern import FernApi, ProbeParam\n", "from fern import FernApi\n"),
        edit(client, "from fern import AsyncFernApi, ProbeParam\n", "from fern import AsyncFernApi\n"),
        edit(
            client,
            "            probe_param=ProbeParam(\n                role=\"string\",\n                level=1,\n            ),\n",
            "            probe_param=\"probeParam\",\n",
        ),
        edit(
            client,
            "                probe_param=ProbeParam(\n                    role=\"string\",\n                    level=1,\n                ),\n",
            "                probe_param=\"probeParam\",\n",
        ),
        edit("reference.md", "client.py#L97-L131", "client.py#L97-L128"),
    ];
    assert_departure(
        ALL_OF_OBJECT_PATH_PARAMETER,
        &edits,
        "object-path-parameter-docstring-example",
    );
    assert_unrelated_difference_reported(
        ALL_OF_OBJECT_PATH_PARAMETER,
        &again(&edits),
        edit(
            client,
            "            region=\"region\",\n",
            "            region=\"elsewhere\",\n",
        ),
    );
}

/// `labels` is a required map query parameter: the pair keys its example by
/// the parameter's own name, which the declared `form` serialization sends as
/// `labels=labels`, a string (#1093).
const MAP_QUERY_PARAMETER: &str = "\
openapi: 3.0.3
info: {title: Hive, version: \"1\"}
paths:
  /colonies:
    get:
      operationId: search_colonies
      tags: [colonies]
      parameters:
        - name: labels
          in: query
          required: true
          schema: {type: object, additionalProperties: {type: string}}
        - name: region
          in: query
          required: true
          schema: {type: string}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: array, items: {type: string}}
";

#[test]
fn a_map_query_parameters_example_is_keyed_apart_from_its_name() {
    let client = "src/fern/colonies/client.py";
    let edits = [
        edit("README.md", "\"key\": \"labels\"", "\"labels\": \"labels\""),
        edit(
            "reference.md",
            "\"key\": \"labels\"",
            "\"labels\": \"labels\"",
        ),
        edit(client, "\"key\": \"labels\"", "\"labels\": \"labels\""),
    ];
    assert_departure(
        MAP_QUERY_PARAMETER,
        &edits,
        "map-query-parameter-example-key",
    );
    assert_unrelated_difference_reported(
        MAP_QUERY_PARAMETER,
        &again(&edits),
        edit(
            client,
            "            region=\"region\",\n",
            "            region=\"elsewhere\",\n",
        ),
    );
}

/// `create_packet`'s body requires `binId` and, through its grandparent
/// `PacketBase`, `grower`; the generated method types both optional and the
/// pair's calls leave them out (#1092).
const ALL_OF_REQUIRED: &str = include_str!(
    "../../../../docs/fern-measurements/naming-acceptance/required-only-members/openapi.yml"
);

#[test]
fn a_property_required_through_all_of_is_passed() {
    let client = "src/fern/client.py";
    let drop = |file: &'static str, depth: usize| {
        let pad = " ".repeat(depth);
        edit(
            file,
            &format!("{pad}bin_id=\"binId\",\n{pad}grower=\"grower\",\n"),
            "",
        )
    };
    let edits = [
        drop("README.md", 4),
        drop("README.md", 8),
        drop("reference.md", 4),
        edit("reference.md", "client.py#L100-L147", "client.py#L100-L145"),
        drop(client, 12),
        drop(client, 16),
    ];
    assert_departure(ALL_OF_REQUIRED, &edits, "allof-required-body-argument");
    assert_unrelated_difference_reported(
        ALL_OF_REQUIRED,
        &again(&edits),
        edit(
            client,
            "            name=\"name\",\n",
            "            name=\"other\",\n",
        ),
    );
}

/// `planFiring` requires its free-form body beside a success response naming
/// an unresolvable pointer; with no importer example the pair's calls send no
/// body (#1092).
const REQUIRED_BODY_FALLBACK: &str = include_str!(
    "../../../../docs/fern-measurements/worked-examples/unresolved-response-optional-body/openapi.yml"
);

#[test]
fn a_required_body_is_passed_where_the_fallback_omits_it() {
    let client = "src/fern/firings/client.py";
    let edits = [
        edit(
            "README.md",
            "client.firings.plan_firing(\n    request={\n        \"string\": {\"key\": \"value\"}\n    },\n)",
            "client.firings.plan_firing()",
        ),
        edit(
            "README.md",
            "client.firings.plan_firing(\n        request={\n            \"string\": {\"key\": \"value\"}\n        },\n    )",
            "client.firings.plan_firing()",
        ),
        edit(
            "reference.md",
            "client.firings.plan_firing(\n    request={\n        \"string\": {\"key\": \"value\"}\n    },\n)",
            "client.firings.plan_firing()",
        ),
        edit("reference.md", "client.py#L30-L56", "client.py#L30-L54"),
        edit("reference.md", "client.py#L58-L84", "client.py#L56-L82"),
        edit("reference.md", "client.py#L86-L112", "client.py#L84-L110"),
        edit(
            client,
            "client.firings.plan_firing(\n            request={\"string\": {\"key\": \"value\"}},\n        )",
            "client.firings.plan_firing()",
        ),
        edit(
            client,
            "client.firings.plan_firing(\n                request={\"string\": {\"key\": \"value\"}},\n            )",
            "client.firings.plan_firing()",
        ),
    ];
    assert_departure(
        REQUIRED_BODY_FALLBACK,
        &edits,
        "required-body-fallback-argument",
    );
    assert_unrelated_difference_reported(
        REQUIRED_BODY_FALLBACK,
        &again(&edits),
        edit(
            client,
            "        client.firings.record_firing(\n",
            "        client.firings.record_firings(\n",
        ),
    );
}

/// `Message` requires `text` beside a bare boolean property, so each SDK
/// types the body unknown; the pair's calls pass its free-form placeholder
/// (#1092).
const BOOLEAN_PROPERTY_OBJECT: &str = include_str!(
    "../../../../docs/fern-measurements/naming-acceptance/boolean-component-schemas/openapi.yml"
);

#[test]
fn an_object_typed_unknown_for_a_boolean_property_passes_its_required_properties() {
    let client = "src/fern/client.py";
    let edits = [
        edit(
            "README.md",
            "    request={\n        \"text\": \"string\"\n    },\n",
            "    request={\"key\": \"value\"},\n",
        ),
        edit(
            "README.md",
            "        request={\n            \"text\": \"string\"\n        },\n",
            "        request={\"key\": \"value\"},\n",
        ),
        edit(
            "reference.md",
            "    request={\n        \"text\": \"string\"\n    },\n",
            "    request={\"key\": \"value\"},\n",
        ),
        edit(
            client,
            "request={\"text\": \"string\"},",
            "request={\"key\": \"value\"},",
        ),
    ];
    assert_departure(
        BOOLEAN_PROPERTY_OBJECT,
        &edits,
        "unsatisfied-body-example-arguments",
    );
    assert_unrelated_difference_reported(
        BOOLEAN_PROPERTY_OBJECT,
        &again(&edits),
        edit(
            client,
            "        client.send_message(\n",
            "        client.send_messages(\n",
        ),
    );
}

/// `Target` is a discriminated `oneOf` whose open `GalaxyTarget` also accepts
/// the first member's value; the pair's calls construct that first member
/// (#1089).
const AMBIGUOUS_FIRST_MEMBER: &str = include_str!(
    "../../../../docs/openapi-surface/handwritten/telescope-renamed-discriminant/openapi.yml"
);

#[test]
fn a_union_member_two_alternatives_accept_gives_way_to_an_exclusive_one() {
    let client = "src/fern/client.py";
    let swap = |file: &'static str, depth: usize| {
        let pad = " ".repeat(depth);
        edit(
            file,
            &format!("\n{pad}target=Target_Galaxy(),\n"),
            &format!("\n{pad}target=Target_Star(\n{pad}    magnitude=1.1,\n{pad}),\n"),
        )
    };
    let edits = [
        edit(
            "README.md",
            "import FernApi, Target_Galaxy",
            "import FernApi, Target_Star",
        ),
        edit(
            "README.md",
            "import AsyncFernApi, Target_Galaxy",
            "import AsyncFernApi, Target_Star",
        ),
        swap("README.md", 4),
        swap("README.md", 8),
        edit(
            "reference.md",
            "import FernApi, Target_Galaxy",
            "import FernApi, Target_Star",
        ),
        swap("reference.md", 4),
        edit("reference.md", "client.py#L101-L127", "client.py#L101-L129"),
        edit("reference.md", "client.py#L129-L157", "client.py#L131-L159"),
        edit(
            client,
            "import FernApi, Target_Galaxy",
            "import FernApi, Target_Star",
        ),
        edit(
            client,
            "import AsyncFernApi, Target_Galaxy",
            "import AsyncFernApi, Target_Star",
        ),
        swap(client, 12),
        swap(client, 16),
    ];
    assert_departure(
        AMBIGUOUS_FIRST_MEMBER,
        &edits,
        "exclusive-union-example-member",
    );
    assert_unrelated_difference_reported(
        AMBIGUOUS_FIRST_MEMBER,
        &again(&edits),
        edit(
            client,
            "        client.queue_observation(\n",
            "        client.queue_observations(\n",
        ),
    );
}

/// `probeParam` is a path parameter its `content` declares as a JSON object:
/// the pair's calls pass its name, which is no JSON (#1093).
const JSON_CONTENT_PATH_PARAMETER: &str =
    include_str!("../../../../docs/openapi-surface/probes/param-content-path.yml");

#[test]
fn a_json_content_path_parameter_is_passed_json_text() {
    let client = "src/fern/client.py";
    let edits = [
        edit(
            "README.md",
            "probe_param=\"{}\",",
            "probe_param=\"probeParam\",",
        ),
        edit(
            "reference.md",
            "probe_param=\"{}\",",
            "probe_param=\"probeParam\",",
        ),
        edit(client, "probe_param=\"{}\",", "probe_param=\"probeParam\","),
    ];
    assert_departure(
        JSON_CONTENT_PATH_PARAMETER,
        &edits,
        "content-parameter-json-example",
    );
    assert_unrelated_difference_reported(
        JSON_CONTENT_PATH_PARAMETER,
        &again(&edits),
        edit(
            client,
            "Request-specific configuration.",
            "Request-level configuration.",
        ),
    );
}

/// `greet` requires three query parameters its `content` declares as JSON,
/// with no `schema` of their own: the object `input` (requiring `name`), the
/// array `ids` (its media example `[31, 32]`), the array `tags` (none) and
/// the recursive `Node` `tree`, whose required `children` only an empty list
/// can seed (trpc's `Category`). The pair's calls pass each its own name, which is no JSON (the query form of
/// #1093, trpc-openapi-app-router's `input` and zulip's `msg_ids`).
const JSON_CONTENT_QUERY_PARAMETERS: &str = "\
openapi: 3.0.3
info: {title: Greeter, version: \"1\"}
paths:
  /greeting:
    get:
      operationId: greet
      tags: [greetings]
      parameters:
        - name: input
          in: query
          required: true
          content:
            application/json:
              schema:
                type: object
                properties: {name: {type: string}}
                required: [name]
                additionalProperties: false
        - name: ids
          in: query
          required: true
          content:
            application/json:
              schema: {type: array, items: {type: integer}}
              example: [31, 32]
        - name: tags
          in: query
          required: true
          content:
            application/json:
              schema: {type: array, items: {type: string}, minItems: 1}
        - name: tree
          in: query
          required: true
          content:
            application/json:
              schema: {$ref: '#/components/schemas/Node'}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: object, properties: {message: {type: string}}}
components:
  schemas:
    Node:
      type: object
      properties:
        name: {type: string}
        children: {type: array, items: {$ref: '#/components/schemas/Node'}}
      required: [name, children]
      additionalProperties: false
";

#[test]
fn json_content_query_parameters_are_passed_json_text() {
    let client = "src/fern/greetings/client.py";
    let mut edits = Vec::new();
    for markdown in ["README.md", "reference.md"] {
        edits.extend([
            edit(
                markdown,
                "input=\"{\\\"name\\\":\\\"string\\\"}\",",
                "input=\"input\",",
            ),
            edit(markdown, "ids=\"[31,32]\",", "ids=\"ids\","),
            edit(markdown, "tags=\"[\\\"string\\\"]\",", "tags=\"tags\","),
            edit(
                markdown,
                "tree=\"{\\\"name\\\":\\\"string\\\",\\\"children\\\":[]}\",",
                "tree=\"tree\",",
            ),
        ]);
    }
    edits.extend([
        edit(client, "input='{\"name\":\"string\"}',", "input=\"input\","),
        edit(client, "ids=\"[31,32]\",", "ids=\"ids\","),
        edit(client, "tags='[\"string\"]',", "tags=\"tags\","),
        edit(
            client,
            "tree='{\"name\":\"string\",\"children\":[]}',",
            "tree=\"tree\",",
        ),
    ]);
    assert_departure(
        JSON_CONTENT_QUERY_PARAMETERS,
        &edits,
        "content-parameter-json-example",
    );
    assert_unrelated_difference_reported(
        JSON_CONTENT_QUERY_PARAMETERS,
        &again(&edits),
        edit(
            client,
            "Request-specific configuration.",
            "Request-level configuration.",
        ),
    );
}

/// `SensorReading`'s own example declares a vent alert holding `levels`, which
/// `VentAlert`'s "Ranged" branch requires and its open "Cleared" one accepts
/// too: the pair's calls pass the alert as declared, which the `oneOf` rejects
/// (#1079).
const AMBIGUOUS_DECLARED_MEMBER: &str = "\
openapi: 3.0.3
info: {title: Panels, version: \"1\"}
paths:
  /boards:
    post:
      operationId: create_board
      tags: [boards]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Board'}
      responses:
        '204': {description: ok}
components:
  schemas:
    Board:
      type: object
      required: [title, reading]
      properties:
        title: {type: string}
        reading:
          oneOf:
            - {$ref: '#/components/schemas/SensorReading'}
            - {$ref: '#/components/schemas/ForecastReading'}
          discriminator:
            propertyName: source
            mapping:
              sensors: '#/components/schemas/SensorReading'
              forecast: '#/components/schemas/ForecastReading'
    SensorReading:
      type: object
      required: [source]
      example:
        source: sensors
        alerts: [{target: vent, operator: above, levels: [high, critical]}]
      properties:
        source: {type: string, enum: [sensors]}
        alerts:
          type: array
          items:
            oneOf:
              - {$ref: '#/components/schemas/BenchAlert'}
              - {$ref: '#/components/schemas/VentAlert'}
            discriminator:
              propertyName: target
              mapping:
                bench: '#/components/schemas/BenchAlert'
                vent: '#/components/schemas/VentAlert'
    ForecastReading:
      type: object
      required: [source]
      properties:
        source: {type: string, enum: [forecast]}
    BenchAlert:
      type: object
      required: [target]
      properties:
        target: {type: string, enum: [bench]}
    VentAlert:
      oneOf:
        - title: Ranged
          type: object
          required: [operator, levels, target]
          properties:
            operator: {type: string}
            levels: {type: array, items: {type: string}}
            target: {type: string, enum: [vent]}
        - title: Cleared
          type: object
          required: [operator, target]
          properties:
            operator: {type: string}
            target: {type: string, enum: [vent]}
";

#[test]
fn a_declared_union_example_two_alternatives_accept_leaves_out_what_separates_them() {
    let client = "src/fern/boards/client.py";
    let markdown = |file: &'static str, depth: usize| {
        let pad = " ".repeat(depth);
        let operator = format!("\n{pad}operator=\"above\",\n");
        let levels = format!(
            "{operator}{pad}levels=[\n{pad}    \"high\",\n{pad}    \"critical\"\n{pad}],\n"
        );
        edit(file, &operator, &levels)
    };
    let docstring = |depth: usize| {
        let pad = " ".repeat(depth);
        let operator = format!("\n{pad}operator=\"above\",\n");
        let levels = format!("{operator}{pad}levels=[\"high\", \"critical\"],\n");
        edit(client, &operator, &levels)
    };
    let edits = [
        markdown("README.md", 16),
        markdown("README.md", 20),
        markdown("reference.md", 16),
        edit("reference.md", "client.py#L29-L67", "client.py#L29-L68"),
        docstring(24),
        docstring(28),
    ];
    assert_departure(
        AMBIGUOUS_DECLARED_MEMBER,
        &edits,
        "unsatisfied-body-example-arguments",
    );
    assert_unrelated_difference_reported(
        AMBIGUOUS_DECLARED_MEMBER,
        &again(&edits),
        edit(client, "operator=\"above\",\n", "operator=\"below\",\n"),
    );
}

/// `rule-redaction-config` requires `redaction_type` beside a `oneOf` whose
/// branches each narrow it: the generated branch model leaves it optional and
/// the pair's calls construct the model empty (#1089).
const PARENT_REQUIRED_PROPERTY: &str = include_str!("gap_ledger_unions_redaction.yml");

#[test]
fn a_property_a_unions_parent_requires_is_passed_to_its_branchs_model() {
    let client = "src/fern/client.py";
    let unwrap = |file: &'static str, depth: usize| {
        let pad = " ".repeat(depth);
        edit(
            file,
            &format!(
                "request=RuleRedactionConfigZero(\n{pad}    redaction_type=RuleRedactionConfigZeroRedactionType.MASK,\n{pad}),"
            ),
            "request=RuleRedactionConfigZero(),",
        )
    };
    let markdown_import = |file: &'static str| {
        edit(
            file,
            "RuleRedactionConfigZero, RuleRedactionConfigZeroRedactionType\n",
            "RuleRedactionConfigZero\n",
        )
    };
    let docstring_import = |class: &str| {
        edit(
            client,
            &format!(
                "        from fern import (\n            {class},\n            RuleRedactionConfigZero,\n            RuleRedactionConfigZeroRedactionType,\n        )\n"
            ),
            &format!("        from fern import {class}, RuleRedactionConfigZero\n"),
        )
    };
    let edits = [
        markdown_import("README.md"),
        unwrap("README.md", 4),
        unwrap("README.md", 8),
        markdown_import("reference.md"),
        unwrap("reference.md", 4),
        edit("reference.md", "client.py#L100-L133", "client.py#L100-L127"),
        docstring_import("FernApi"),
        docstring_import("AsyncFernApi"),
        unwrap(client, 12),
        unwrap(client, 16),
    ];
    assert_departure(
        PARENT_REQUIRED_PROPERTY,
        &edits,
        "unsatisfied-body-example-arguments",
    );
    assert_unrelated_difference_reported(
        PARENT_REQUIRED_PROPERTY,
        &again(&edits),
        edit(
            client,
            "        client.create_rule(\n",
            "        client.create_rules(\n",
        ),
    );
}

/// `Course` maps `grill` to a union of objects, whose wrapper passes no
/// branch's own fields: the pair's calls construct `Course_Grill()`, which no
/// alternative accepts (#1089).
const UNSATISFIED_FIRST_MEMBER: &str =
    include_str!("../../../../docs/openapi-surface/probes/kitchen-nested-mapping-target.yml");

#[test]
fn a_union_member_no_alternative_accepts_gives_way_to_an_exclusive_one() {
    let client = "src/fern/client.py";
    let swap = |file: &'static str, depth: usize| {
        let pad = " ".repeat(depth);
        edit(
            file,
            &format!("request=Course_Pastry(\n{pad}    item=\"item\",\n{pad}),"),
            "request=Course_Grill(),",
        )
    };
    let edits = [
        edit("README.md", "Api, Course_Pastry\n", "Api, Course_Grill\n"),
        swap("README.md", 4),
        swap("README.md", 8),
        edit(
            "reference.md",
            "Api, Course_Pastry\n",
            "Api, Course_Grill\n",
        ),
        swap("reference.md", 4),
        edit("reference.md", "client.py#L100-L127", "client.py#L100-L125"),
        edit(
            client,
            "import Course_Pastry, FernApi\n",
            "import Course_Grill, FernApi\n",
        ),
        edit(client, "Api, Course_Pastry\n", "Api, Course_Grill\n"),
        swap(client, 12),
        swap(client, 16),
    ];
    assert_departure(
        UNSATISFIED_FIRST_MEMBER,
        &edits,
        "exclusive-union-example-member",
    );
    assert_unrelated_difference_reported(
        UNSATISFIED_FIRST_MEMBER,
        &again(&edits),
        edit(
            client,
            "        client.fire_ticket(\n",
            "        client.fire_tickets(\n",
        ),
    );
}

/// `SurveyEntry` maps `level` to a number or a `GaugeReading`, which the
/// wrapper holds whole in `value`: the pair's docstrings construct
/// `SurveyEntry_Level(value=1.1)`, which no alternative accepts, and its
/// Markdown the same member with an empty `level=` (#1089).
const UNSATISFIED_WRAPPED_MEMBER: &str = "\
openapi: 3.0.3
info:
  title: Tidepool Survey
  version: 1.0.0
  description: Volunteers log what they find in a rock pool at low tide.
servers:
  - url: https://survey.tidepool.example
paths:
  /pools/{poolId}/entries:
    post:
      operationId: logEntry
      summary: Log one survey entry for a pool.
      parameters:
        - name: poolId
          in: path
          required: true
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SurveyEntry'
      responses:
        '200':
          description: The entry as stored.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/SurveyEntry'
components:
  schemas:
    SurveyEntry:
      description: One thing a volunteer recorded at the pool.
      oneOf:
        - $ref: '#/components/schemas/WaterLevel'
        - $ref: '#/components/schemas/CreatureSighting'
      discriminator:
        propertyName: entryType
        mapping:
          level: '#/components/schemas/WaterLevel'
          sighting: '#/components/schemas/CreatureSighting'
    WaterLevel:
      oneOf:
        - $ref: '#/components/schemas/DepthCentimetres'
        - $ref: '#/components/schemas/GaugeReading'
    DepthCentimetres:
      type: number
    GaugeReading:
      type: object
      required:
        - entryType
        - gauge
        - centimetres
      properties:
        entryType:
          type: string
        gauge:
          type: string
        centimetres:
          type: number
    CreatureSighting:
      type: object
      required:
        - entryType
        - species
      properties:
        entryType:
          type: string
        species:
          type: string
        count:
          type: integer
";

#[test]
fn a_wrapped_member_no_alternative_accepts_gives_way_to_an_exclusive_one() {
    let client = "src/fern/client.py";
    let markdown = |file: &'static str, depth: usize| {
        let pad = " ".repeat(depth);
        edit(
            file,
            &format!("request=SurveyEntry_Sighting(\n{pad}    species=\"species\",\n{pad}),"),
            &format!("request=SurveyEntry_Level(\n{pad}    level=,\n{pad}),"),
        )
    };
    let docstring = |depth: usize| {
        let pad = " ".repeat(depth);
        edit(
            client,
            &format!("request=SurveyEntry_Sighting(\n{pad}    species=\"species\",\n{pad}),"),
            "request=SurveyEntry_Level(value=1.1),",
        )
    };
    let import = |file: &'static str| {
        edit(
            file,
            "Api, SurveyEntry_Sighting\n",
            "Api, SurveyEntry_Level\n",
        )
    };
    let edits = [
        import("README.md"),
        markdown("README.md", 4),
        markdown("README.md", 8),
        import("reference.md"),
        markdown("reference.md", 4),
        edit("reference.md", "client.py#L109-L140", "client.py#L109-L138"),
        import(client),
        docstring(12),
        docstring(16),
    ];
    assert_departure(
        UNSATISFIED_WRAPPED_MEMBER,
        &edits,
        "exclusive-union-example-member",
    );
    assert_unrelated_difference_reported(
        UNSATISFIED_WRAPPED_MEMBER,
        &again(&edits),
        edit(
            client,
            "            pool_id=\"poolId\",\n",
            "            pool_id=\"otherPool\",\n",
        ),
    );
}

/// `RampRequest` composes `amount` with a `oneOf` whose branches each require
/// more, one of them through its own `allOf`: the pair's calls pass `amount`
/// alone, which no branch accepts (#1089).
const COMPOSED_BRANCHES: &str = include_str!(
    "../../../../docs/fern-measurements/type-lowering/union-branch-flattening/openapi.yml"
);

#[test]
fn a_body_whose_branches_require_more_passes_the_first_branchs_properties() {
    let client = "src/fern/ramps/client.py";
    let call = |file: &'static str, depth: usize| {
        let pad = " ".repeat(depth);
        edit(
            file,
            &format!(
                "{pad}direction=RampRequestDirection.ON_RAMP,\n{pad}source=FiatSource(\n{pad}    currency=\"currency\",\n{pad}),\n"
            ),
            "",
        )
    };
    let markdown_import = |file: &'static str| {
        edit(
            file,
            "FernApi, FiatSource\nfrom fern.ramps import RampRequestDirection\n",
            "FernApi\n",
        )
    };
    let docstring_import = |class: &str| {
        edit(
            client,
            &format!(
                "        from fern.ramps import RampRequestDirection\n\n        from fern import {class}, FiatSource\n"
            ),
            &format!("        from fern import {class}\n"),
        )
    };
    let edits = [
        edit(
            "README.md",
            "import FernApi, FiatSource\nfrom fern.ramps import RampRequestDirection\n",
            "import FernApi\n",
        ),
        edit(
            "README.md",
            "from fern.ramps import RampRequestDirection\n",
            "",
        ),
        edit("README.md", "AsyncFernApi, FiatSource\n", "AsyncFernApi\n"),
        call("README.md", 4),
        call("README.md", 8),
        markdown_import("reference.md"),
        call("reference.md", 4),
        edit("reference.md", "client.py#L34-L98", "client.py#L34-L92"),
        edit("reference.md", "client.py#L100-L122", "client.py#L94-L116"),
        edit("reference.md", "client.py#L124-L146", "client.py#L118-L140"),
        docstring_import("FernApi"),
        docstring_import("AsyncFernApi"),
        call(client, 12),
        call(client, 16),
    ];
    assert_departure(
        COMPOSED_BRANCHES,
        &edits,
        "unsatisfied-body-example-arguments",
    );
    assert_unrelated_difference_reported(
        COMPOSED_BRANCHES,
        &again(&edits),
        edit(
            client,
            "            amount=\"amount\",\n",
            "            amount=\"other\",\n",
        ),
    );
}

/// `Dispatch` is typed unknown, and both its open members accept the pair's
/// `{"key": "value"}`; the tag alone picks one (#1089).
const UNKNOWN_TAGGED_BODY: &str = include_str!(
    "../../../../docs/fern-measurements/handed-off/remeasure/nullable-union-and-unknown-body/openapi.yml"
);

#[test]
fn an_unknown_body_several_tagged_members_accept_passes_the_first_members_tag() {
    let client = "src/fern/client.py";
    let edits = [
        edit(
            "README.md",
            "request={\n        \"kind\": \"parcel\"\n    },",
            "request={\"key\": \"value\"},",
        ),
        edit(
            "README.md",
            "request={\n            \"kind\": \"parcel\"\n        },",
            "request={\"key\": \"value\"},",
        ),
        edit(
            "reference.md",
            "request={\n        \"kind\": \"parcel\"\n    },",
            "request={\"key\": \"value\"},",
        ),
        edit(
            client,
            "request={\"kind\": \"parcel\"},",
            "request={\"key\": \"value\"},",
        ),
    ];
    assert_departure(
        UNKNOWN_TAGGED_BODY,
        &edits,
        "unsatisfied-body-example-arguments",
    );
    assert_unrelated_difference_reported(
        UNKNOWN_TAGGED_BODY,
        &again(&edits),
        edit(
            client,
            "        client.dispatch(\n",
            "        client.dispatches(\n",
        ),
    );
}

sdk_env_full_schema!("worked_call_validity.rs";
    a_required_query_array_is_passed_in_every_worked_call,
    a_required_query_array_of_nullable_items_is_passed_an_item_in_docstrings,
    an_object_path_parameter_is_constructed_in_docstrings,
    an_object_path_parameter_holding_a_datetime_is_constructed_in_docstrings,
    an_object_path_parameter_composed_through_all_of_is_constructed_in_docstrings,
    a_map_query_parameters_example_is_keyed_apart_from_its_name,
    a_property_required_through_all_of_is_passed,
    a_required_body_is_passed_where_the_fallback_omits_it,
    an_object_typed_unknown_for_a_boolean_property_passes_its_required_properties,
    a_union_member_two_alternatives_accept_gives_way_to_an_exclusive_one,
    a_json_content_path_parameter_is_passed_json_text,
    json_content_query_parameters_are_passed_json_text,
    a_declared_union_example_two_alternatives_accept_leaves_out_what_separates_them,
    a_property_a_unions_parent_requires_is_passed_to_its_branchs_model,
    a_union_member_no_alternative_accepts_gives_way_to_an_exclusive_one,
    a_wrapped_member_no_alternative_accepts_gives_way_to_an_exclusive_one,
    a_body_whose_branches_require_more_passes_the_first_branchs_properties,
    an_unknown_body_several_tagged_members_accept_passes_the_first_members_tag,
);
