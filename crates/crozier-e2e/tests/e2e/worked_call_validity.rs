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

sdk_env_full_schema!("worked_call_validity.rs";
    a_required_query_array_is_passed_in_every_worked_call,
    a_required_query_array_of_nullable_items_is_passed_an_item_in_docstrings,
    an_object_path_parameter_is_constructed_in_docstrings,
    a_map_query_parameters_example_is_keyed_apart_from_its_name,
    a_property_required_through_all_of_is_passed,
    a_required_body_is_passed_where_the_fallback_omits_it,
    an_object_typed_unknown_for_a_boolean_property_passes_its_required_properties,
    a_union_member_two_alternatives_accept_gives_way_to_an_exclusive_one,
    a_json_content_path_parameter_is_passed_json_text,
);
