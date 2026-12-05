//! The golden runtime failures the certified-pair gap ledger measured
//! (`golden-runtime-failures.tsv`, Fern CLI 5.216.0 / fern-python-sdk 5.42.0):
//! generated packages the pair writes that cannot be imported or whose models
//! never complete, each repaired in `src/` as a catalogued `fern-defect`
//! departure. Each journey generates one small document of the failing shape
//! through the compiled binary and imports and drives the generated package
//! under the SDK's own runtime dependencies (`runtime_python_env`), each in a
//! fresh interpreter so no earlier import hides the order that fails.

use std::path::{Path, PathBuf};

use super::{crozier, documentation_audit, runtime_python_env};

/// Generate `spec` (named `name`) in `mode` into `dir/out-<mode>`, asserting
/// success.
fn generate(dir: &Path, name: &str, spec: &str, mode: &str) -> PathBuf {
    std::fs::write(dir.join(name), spec).expect("write spec");
    let out = dir.join(format!("out-{mode}"));
    crozier()
        .current_dir(dir)
        .args(["generate", "python", "--spec", name, "--output"])
        .arg(&out)
        .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
        .assert()
        .success();
    out
}

/// Run `code` in a fresh interpreter over the generated package at `out`,
/// requiring it to succeed and print exactly `expected` (line endings aside).
fn assert_python(python: &Path, out: &Path, code: &str, expected: &str) {
    let output = std::process::Command::new(python)
        .args(["-c", code])
        .current_dir(out.join("src"))
        .env("PYTHONDONTWRITEBYTECODE", "1")
        .env_remove("PYTHONPATH")
        .output()
        .expect("run python");
    let stdout = String::from_utf8_lossy(&output.stdout);
    let stderr = String::from_utf8_lossy(&output.stderr);
    assert!(
        output.status.success(),
        "{code}\nfailed in {}:\n{stderr}",
        out.display()
    );
    // Windows' `print` ends each line with `\r\n`; compare the lines alone.
    let stdout = stdout.replace("\r\n", "\n");
    assert_eq!(stdout.trim_end(), expected, "{code}\n{stderr}");
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// rapidata-identity's shape: a `Client` tag, whose client package `client`
/// sits beside the root client's module `client.py`.
const CLIENT_TAG: &str = "\
openapi: 3.0.3
info: {title: Identity, version: \"1\"}
paths:
  /clients:
    get:
      tags: [Client]
      operationId: get_clients
      parameters:
        - name: sort
          in: query
          schema: {type: string, enum: [name, created]}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: array, items: {type: string}}
  /customers:
    get:
      tags: [Customer]
      operationId: get_customers
      responses:
        '200': {description: ok}
";

/// `client-package-module-shadow`: the pair's `client/` package shadows
/// `client.py`, so `from fern import FernApi` raises ImportError. crozier's
/// package is `client_/`; the root client imports, keeps the attribute
/// `client`, re-exports the package's enum, and every documented call and
/// `reference.md` link names a file the tree holds.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_a_client_tag_package_imports_beside_the_root_client() {
    let python = runtime_python_env().expect("SDK runtime environment");
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = generate(dir.path(), "openapi.yml", CLIENT_TAG, mode);
        assert!(out.join("src/fern/client.py").is_file());
        assert!(out.join("src/fern/client_/client.py").is_file());
        assert!(!out.join("src/fern/client").exists());
        let reference = read(&out, "reference.md");
        assert!(
            reference.contains("src/fern/client_/client.py"),
            "{reference}"
        );
        let audit = documentation_audit::failures(&out);
        assert!(audit.is_empty(), "{}", audit.join("\n"));
        assert_python(
            &python,
            &out,
            "from fern import AsyncFernApi, FernApi, GetClientsRequestSort\n\
             import fern.client_ as package\n\
             client = FernApi(base_url='http://localhost')\n\
             print(type(client.client).__name__, type(client.customer).__name__)\n\
             print(type(AsyncFernApi(base_url='http://localhost').client).__name__)\n\
             print(package.GetClientsRequestSort is GetClientsRequestSort)",
            "ClientClient CustomerClient\nAsyncClientClient\nTrue",
        );
    }
}

/// apideck accounting's, ere-ps-app's and nussknacker's shape: a model whose
/// field is an alias of itself (`NodeList = typing.List[Node]`,
/// `NodeMap = typing.Dict[str, Node]`).
const CYCLIC_ALIASES: &str = "\
openapi: 3.0.3
info: {title: Outline, version: \"1\"}
paths:
  /nodes:
    get:
      operationId: get_node
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: \"#/components/schemas/Node\"}
components:
  schemas:
    Node:
      type: object
      properties:
        children: {$ref: \"#/components/schemas/NodeList\"}
        named: {$ref: \"#/components/schemas/NodeMap\"}
    NodeList:
      type: array
      items: {$ref: \"#/components/schemas/Node\"}
    NodeMap:
      type: object
      additionalProperties: {$ref: \"#/components/schemas/Node\"}
";

/// `cyclic-alias-forward-ref`: imported first, the pair's alias module raises
/// a circular-import ImportError. crozier's aliases import first, each in a
/// fresh interpreter, and the model validates a nested payload through both.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_a_cyclic_alias_imports_first_and_validates() {
    let python = runtime_python_env().expect("SDK runtime environment");
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = generate(dir.path(), "openapi.yml", CYCLIC_ALIASES, mode);
        let node = read(&out, "src/fern/types/node.py");
        assert!(
            node.contains("NodeList=typing.List[Node]")
                && node.contains("NodeMap=typing.Dict[str, Node]"),
            "{node}"
        );
        for alias in ["NodeList", "NodeMap"] {
            assert_python(
                &python,
                &out,
                &format!("from fern.types import {alias}\nprint({alias} is not None)"),
                "True",
            );
        }
        assert_python(
            &python,
            &out,
            "from fern.types import NodeMap, NodeList, Node\n\
             from fern.core.pydantic_utilities import parse_obj_as\n\
             node = parse_obj_as(Node, {'children': [{'named': {'a': {'children': []}}}]})\n\
             print(type(node.children[0].named['a']).__name__)",
            "Node",
        );
    }
}

/// cradl's shape: `Label.value` names, through the plain alias `LabelValue`,
/// the cyclic alias `LabelList`, which writes its items' classes as strings.
const QUOTED_THROUGH_ALIASES: &str = "\
openapi: 3.0.3
info: {title: Labels, version: \"1\"}
paths:
  /labels:
    get:
      operationId: get_label
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: \"#/components/schemas/Label\"}
components:
  schemas:
    Label:
      type: object
      required: [name, value]
      properties:
        name: {type: string}
        value:
          anyOf:
            - {type: string, nullable: true}
            - {$ref: \"#/components/schemas/labelList\", nullable: true}
    labelList:
      anyOf:
        - type: array
          items:
            type: object
            required: [name, value]
            properties:
              name: {type: string}
              value:
                anyOf:
                  - {type: string, nullable: true}
                  - {$ref: \"#/components/schemas/labelList\", nullable: true}
        - type: array
          items:
            type: array
            items:
              type: object
              required: [name, value]
              properties:
                name: {type: string}
                value:
                  anyOf:
                    - {type: string, nullable: true}
                    - {$ref: \"#/components/schemas/labelList\", nullable: true}
";

/// `alias-quoted-forward-names`: the pair's `Label` is never fully defined, so
/// `parse_obj_as(Label, …)` raises PydanticUserError. crozier's passes the
/// names the alias quotes and parses a nested payload into its classes.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_a_model_reaching_a_quoted_alias_through_aliases_validates() {
    let python = runtime_python_env().expect("SDK runtime environment");
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = generate(dir.path(), "openapi.yml", QUOTED_THROUGH_ALIASES, mode);
        let label = read(&out, "src/fern/types/label.py");
        assert!(
            label.contains("from .label_list_zero_item import LabelListZeroItem")
                && label.contains("LabelListZeroItem=LabelListZeroItem"),
            "{label}"
        );
        assert_python(
            &python,
            &out,
            "from fern.types import Label\n\
             from fern.core.pydantic_utilities import parse_obj_as\n\
             label = parse_obj_as(Label, {'name': 'a', 'value': [{'name': 'b', 'value': [[{'name': 'c', 'value': 'd'}]]}]})\n\
             print(type(label.value[0]).__name__, type(label.value[0].value[0][0]).__name__)",
            "LabelListZeroItem LabelListOneItemItem",
        );
    }
}

/// helixdb's shape: the union wrappers of `QueryRequest` name, through the
/// plain alias `QueryParameters`, the self-recursive `QueryParameterValue`.
const SELF_RECURSIVE_THROUGH_ALIAS: &str = "\
openapi: 3.1.0
info: {title: Queries, version: \"1\"}
paths:
  /queries:
    post:
      operationId: run_query
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: \"#/components/schemas/QueryRequest\"}
      responses:
        '200': {description: ok}
components:
  schemas:
    QueryRequest:
      oneOf:
        - $ref: \"#/components/schemas/ReadQueryRequest\"
        - $ref: \"#/components/schemas/WriteQueryRequest\"
      discriminator:
        propertyName: request_type
        mapping:
          read: \"#/components/schemas/ReadQueryRequest\"
          write: \"#/components/schemas/WriteQueryRequest\"
    ReadQueryRequest:
      type: object
      required: [request_type]
      properties:
        request_type: {const: read}
        parameters: {$ref: \"#/components/schemas/QueryParameters\"}
        parameter_types: {$ref: \"#/components/schemas/QueryParameterTypes\"}
    WriteQueryRequest:
      type: object
      required: [request_type]
      properties:
        request_type: {const: write}
        parameters: {$ref: \"#/components/schemas/QueryParameters\"}
        parameter_types: {$ref: \"#/components/schemas/QueryParameterTypes\"}
    QueryParameters:
      type: object
      additionalProperties: {$ref: \"#/components/schemas/QueryParameterValue\"}
    QueryParameterValue:
      anyOf:
        - {type: \"null\"}
        - {type: boolean}
        - {type: integer}
        - {type: string}
        - {type: array, items: {$ref: \"#/components/schemas/QueryParameterValue\"}}
        - {type: object, additionalProperties: {$ref: \"#/components/schemas/QueryParameterValue\"}}
    QueryParameterTypes:
      type: object
      additionalProperties: {$ref: \"#/components/schemas/QueryParameterType\"}
    QueryParameterType:
      oneOf:
        - {type: string, enum: [bool, i64, string]}
        - type: object
          required: [array]
          properties:
            array: {$ref: \"#/components/schemas/QueryParameterType\"}
";

/// `alias-quoted-forward-names`: the pair's `QueryRequest_Read` is never fully
/// defined, so validating it raises PydanticUserError. crozier's wrappers pass
/// the recursive alias and validate a nested request.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_a_union_wrapper_reaching_a_self_recursive_alias_validates() {
    let python = runtime_python_env().expect("SDK runtime environment");
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = generate(
            dir.path(),
            "openapi.yml",
            SELF_RECURSIVE_THROUGH_ALIAS,
            mode,
        );
        let request = read(&out, "src/fern/types/query_request.py");
        assert!(
            request.contains("from .query_parameter_value import QueryParameterValue")
                && request.contains("QueryParameterValue=QueryParameterValue"),
            "{request}"
        );
        assert_python(
            &python,
            &out,
            "from fern.types import QueryRequest_Read, QueryRequest_Write\n\
             read = QueryRequest_Read.model_validate({'request_type': 'read', 'parameters': {'a': [1, {'b': 'c'}, None]}})\n\
             write = QueryRequest_Write.model_validate({'request_type': 'write', 'parameters': {'n': 2}})\n\
             print(read.parameters, write.parameters)",
            "{'a': [1, {'b': 'c'}, None]} {'n': 2}",
        );
    }
}

/// npq-registration's shape: an enum whose values `created_at` and
/// `-created_at` derive one member name.
const COLLIDING_ENUM: &str = "\
openapi: 3.0.3
info: {title: Registrations, version: \"1\"}
paths:
  /registrations:
    get:
      operationId: list_registrations
      parameters:
        - name: sort
          in: query
          schema: {$ref: \"#/components/schemas/SortingOptions\"}
      responses:
        '200': {description: ok}
components:
  schemas:
    SortingOptions:
      type: string
      enum: [created_at, -created_at, updated_at]
";

/// `colliding-enum-member-names`: the pair's enum declares `CREATED_AT` twice
/// and raises TypeError on import. crozier's imports, keeps every value,
/// round-trips each through its own member and visits each with its own
/// callback.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_colliding_enum_members_import_and_round_trip() {
    let python = runtime_python_env().expect("SDK runtime environment");
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "openapi.yml", COLLIDING_ENUM, "python-enums");
    assert_python(
        &python,
        &out,
        "from fern.types import SortingOptions\n\
         print([(m.name, m.value) for m in SortingOptions])\n\
         print([SortingOptions(v.value) is v for v in SortingOptions])\n\
         print([v.visit(created_at=lambda: 1, created_at_1=lambda: 2, updated_at=lambda: 3) for v in SortingOptions])",
        "[('CREATED_AT', 'created_at'), ('CREATED_AT_1', '-created_at'), ('UPDATED_AT', 'updated_at')]\n\
         [True, True, True]\n\
         [1, 2, 3]",
    );
}
