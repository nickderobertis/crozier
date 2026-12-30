//! Worked-example values a schema rejects, and the value crozier writes in
//! their place.
//!
//! Fern constructs a worked example's value without checking the schema it
//! documents: a string is written as its own parameter or property name, so
//! discord's `guild_id` is `"guild_id"` beneath `pattern: ^(0|[1-9][0-9]*)$`.
//! [`ValueConstraints`] holds the in-scope validation keywords of the schema one
//! value documents, read once from the parsed document; [`ValueConstraints::verdict`]
//! decides whether a value satisfies them, and [`ValueConstraints::choose`] picks
//! the value crozier writes instead: the schema's own declared example, else its
//! `default`, each only when the schema accepts it, else a value constructed
//! deterministically to satisfy every keyword. `docs/departures/evidence/invalid-example-values/`
//! records every such value in the committed Fern trees.
//!
//! The keywords in scope are a string's `pattern`, `minLength`, `maxLength`,
//! `enum` and `const`; a number's `minimum`, `maximum`, `exclusiveMinimum`,
//! `exclusiveMaximum` and `multipleOf`; an array's `minItems` and `maxItems`;
//! the formats [`Format`] names; and a scalar's decidable `oneOf` or `anyOf`
//! ([`Alternatives`]). Any other keyword or format is out of scope: it neither
//! rejects a value here nor blocks a repair.

use std::fmt;

use serde_json::Value;

use indexmap::IndexMap;

use crate::openapi::{Composition, OpenApi, Schema};

/// What a request body's schema demands of a worked call beyond the
/// properties it requires, where a call passing only those sends a body the
/// schema rejects: a `minProperties` of an object whose properties are all
/// optional, a `oneOf` or `anyOf` whose alternatives each require properties
/// (`RunsCancel` takes `status`, or `thread_id` and `run_ids`), or a required
/// form body none of whose fields is required, which an SDK sends no body for
/// when no field is passed.
#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct BodyDemands {
    /// The fewest properties the body holds.
    pub min_properties: usize,
    /// The alternatives' required property names, one list each; a body
    /// satisfies one of them.
    pub arms: Vec<Vec<String>>,
    /// Whether the body must hold some property at all: a required form.
    pub non_empty: bool,
    /// The keyword composing [`Self::arms`]: under a `oneOf`, a value
    /// satisfying two of them is rejected as surely as one satisfying none.
    pub arms_composition: Composition,
    /// The names the body's `if` requires, and the names its `else`
    /// requires, which a body lacking one of the former must hold (Fergus's
    /// job, whose `else` is `CreateNonDraftJob` unless `isDraft` is passed).
    pub otherwise: Option<Box<(Vec<String>, Vec<String>)>>,
    /// The properties an `if` of nothing but `properties` names, and the
    /// names its `then` requires, which a body holding none of the former
    /// must hold: such an `if` holds for an object lacking every property it
    /// names (tamoss's video essence parameters, whose `frame_rate` is
    /// required unless `vfr` is passed).
    pub absent_then: Option<Box<(Vec<String>, Vec<String>)>>,
    /// Where the object is the first alternative of a `oneOf` of open objects
    /// requiring nothing, the property that keeps every other alternative
    /// from accepting its value ([`separating_property`]).
    pub separating: Option<String>,
    /// The names the complete schema requires through its `allOf` members at
    /// any depth and not on its root, which a generated model may leave optional where Fern's
    /// lowering collapses a member's requiredness (seed-vault's
    /// `PacketCreateLabelled`, whose last member requires `binId` and whose
    /// grandparent `PacketBase` requires `grower`). A call passes each one the
    /// body declares (crozier#1092). Boxed, as [`Self::otherwise`] is, to keep
    /// the demands small where most bodies have none.
    pub required: Option<Box<Vec<String>>>,
}

impl BodyDemands {
    /// The demands of the body `schema` (a form's when `form`, required when
    /// `required`), its `$ref`s resolved in `schemas`, and the names of the
    /// properties it and its `allOf` members declare.
    #[must_use]
    pub fn of(
        schema: &Schema,
        schemas: &IndexMap<String, Schema>,
        form: bool,
        required: bool,
    ) -> (Self, Vec<String>) {
        fn resolve<'s>(
            mut schema: &'s Schema,
            schemas: &'s IndexMap<String, Schema>,
        ) -> &'s Schema {
            for _ in 0..MAX_DEPTH {
                let target = schema
                    .reference
                    .as_deref()
                    .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
                    .and_then(|key| schemas.get(key));
                match target {
                    Some(target) => schema = target,
                    None => break,
                }
            }
            schema
        }
        let root = resolve(schema, schemas);
        let mut parts = vec![root];
        parts.extend(
            root.all_of
                .iter()
                .flatten()
                .map(|member| resolve(member, schemas)),
        );
        let mut names: Vec<String> = Vec::new();
        let mut demands = Self {
            non_empty: form && required,
            ..Self::default()
        };
        for part in &parts {
            for name in part.properties.keys() {
                if !names.contains(name) {
                    names.push(name.clone());
                }
            }
            if let Some(n) = part
                .unmodeled_keywords
                .get("minProperties")
                .and_then(Value::as_u64)
                .and_then(|n| usize::try_from(n).ok())
            {
                demands.min_properties = demands.min_properties.max(n);
            }
            if demands.arms.is_empty()
                && part
                    .sibling_required_alternatives
                    .iter()
                    .all(|arm| !arm.is_empty())
            {
                demands.arms.clone_from(&part.sibling_required_alternatives);
                if !demands.arms.is_empty() {
                    demands.arms_composition = Composition::OneOf;
                }
            }
            // A discriminated union is a union type whose members the call
            // constructs, not alternatives it fills; and a `oneOf` two of whose
            // members require the same names admits no body at all when both
            // require nothing else (the certified pair's measurement
            // `inherited-discriminator-tags` adds a pet as `{}` to `Cat` and
            // `Dog`, which each require only `species`), so neither demands.
            if demands.otherwise.is_none() {
                let condition: Vec<String> = part
                    .conditional
                    .as_ref()
                    .and_then(|condition| condition.get("required"))
                    .and_then(Value::as_array)
                    .map(|names| {
                        names
                            .iter()
                            .filter_map(|name| name.as_str().map(str::to_owned))
                            .collect()
                    })
                    .unwrap_or_default();
                let otherwise = part
                    .unmodeled_keywords
                    .get("else")
                    .and_then(|schema| serde_json::from_value::<Schema>(schema.clone()).ok());
                if let (false, Some(otherwise)) = (condition.is_empty(), otherwise) {
                    let required: Vec<String> = resolve(&otherwise, schemas)
                        .required
                        .iter()
                        .cloned()
                        .collect();
                    if !required.is_empty() {
                        demands.otherwise = Some(Box::new((condition, required)));
                    }
                }
            }
            if demands.absent_then.is_none() {
                let condition = part
                    .conditional
                    .as_deref()
                    .and_then(Value::as_object)
                    .filter(|condition| {
                        condition.keys().all(|key| {
                            matches!(key.as_str(), "properties" | "title" | "description")
                        })
                    })
                    .and_then(|condition| condition.get("properties"))
                    .and_then(Value::as_object)
                    .map(|properties| properties.keys().cloned().collect::<Vec<String>>())
                    .unwrap_or_default();
                let then = part
                    .unmodeled_keywords
                    .get("then")
                    .and_then(|schema| serde_json::from_value::<Schema>(schema.clone()).ok());
                if let (false, Some(then)) = (condition.is_empty(), then) {
                    let required: Vec<String> =
                        resolve(&then, schemas).required.iter().cloned().collect();
                    if !required.is_empty() {
                        demands.absent_then = Some(Box::new((condition, required)));
                    }
                }
            }
            let alternatives = part.one_of.as_ref().or(part.any_of.as_ref());
            if demands.arms.is_empty() && part.discriminator.is_none() {
                if let Some(members) = alternatives.filter(|members| !members.is_empty()) {
                    let arms: Vec<Vec<String>> = members
                        .iter()
                        .map(|member| {
                            // A branch requires what its `allOf` does too
                            // (`union-branch-flattening`'s
                            // `InstructedOffRampProperties`).
                            let mut names = Vec::new();
                            required_through_all_of(member, schemas, 0, &mut names);
                            names
                        })
                        .collect();
                    let distinct = part.one_of.is_none()
                        || arms.iter().enumerate().all(|(index, arm)| {
                            arms[index + 1..].iter().all(|other| {
                                let mut left = arm.clone();
                                let mut right = other.clone();
                                left.sort();
                                right.sort();
                                left != right
                            })
                        });
                    if distinct && arms.iter().all(|arm| !arm.is_empty()) {
                        demands.arms = arms;
                        demands.arms_composition = if part.one_of.is_some() {
                            Composition::OneOf
                        } else {
                            Composition::AnyOf
                        };
                    }
                }
            }
        }
        // A body that requires a property holds one in every call, which
        // passes its required arguments.
        if parts.iter().any(|part| !part.required.is_empty()) {
            demands.non_empty = false;
        }
        fn required_through_all_of(
            schema: &Schema,
            schemas: &IndexMap<String, Schema>,
            depth: usize,
            out: &mut Vec<String>,
        ) {
            if depth > MAX_DEPTH {
                return;
            }
            let schema = resolve(schema, schemas);
            for name in &schema.required {
                if !out.contains(name) {
                    out.push(name.clone());
                }
            }
            for member in schema.all_of.iter().flatten() {
                required_through_all_of(member, schemas, depth + 1, out);
            }
        }
        let mut required = Vec::new();
        required_through_all_of(schema, schemas, 0, &mut required);
        // The root's own required names are the model's required fields. A name
        // whose property is a `$ref` to a `readOnly` schema is demanded of no
        // call, as the pair leaves it out: Synack's `UserRoleCredential` takes
        // `createdBy` (`$ref OperationUserUID`) from the `Creatable` it extends.
        // One marked `readOnly` itself is still demanded, as ConsoleMe's
        // `account_id` is (`allof-required-body-argument`).
        fn refers_to_read_only(
            schema: &Schema,
            schemas: &IndexMap<String, Schema>,
            name: &str,
            depth: usize,
        ) -> bool {
            if depth > MAX_DEPTH {
                return false;
            }
            let schema = resolve(schema, schemas);
            schema.properties.get(name).is_some_and(|property| {
                property.reference.is_some() && resolve(property, schemas).read_only == Some(true)
            }) || schema
                .all_of
                .iter()
                .flatten()
                .any(|member| refers_to_read_only(member, schemas, name, depth + 1))
        }
        required.retain(|name| {
            !root.required.contains(name) && !refers_to_read_only(schema, schemas, name, 0)
        });
        demands.required = (!required.is_empty()).then(|| Box::new(required));
        (demands, names)
    }

    /// The names of `shown` a value must leave out to satisfy exactly one of
    /// a `oneOf`'s alternatives where it satisfies several: every name another
    /// satisfied alternative requires and the first satisfied one does not,
    /// none of them `kept`. Empty where at most one is satisfied, the
    /// alternatives are an `anyOf`'s, or no such choice exists (one satisfied
    /// alternative's names all belong to the first's, or a name to leave out
    /// is `kept`).
    #[must_use]
    pub fn surplus<'a>(&self, shown: &[&'a str], kept: &dyn Fn(&str) -> bool) -> Vec<&'a str> {
        let satisfied: Vec<&Vec<String>> = self
            .arms
            .iter()
            .filter(|arm| arm.iter().all(|name| shown.contains(&name.as_str())))
            .collect();
        let Some((first, others)) = satisfied.split_first() else {
            return Vec::new();
        };
        if self.arms_composition == Composition::AnyOf || others.is_empty() {
            return Vec::new();
        }
        let out: Vec<&'a str> = shown
            .iter()
            .copied()
            .filter(|name| {
                !first.iter().any(|wanted| wanted == name)
                    && others
                        .iter()
                        .any(|arm| arm.iter().any(|other| other == name))
            })
            .collect();
        let separates = others
            .iter()
            .all(|arm| arm.iter().any(|name| out.contains(&name.as_str())));
        if separates && !out.iter().any(|name| kept(name)) {
            out
        } else {
            Vec::new()
        }
    }

    /// Whether the schema demands nothing beyond its required properties.
    #[must_use]
    pub fn is_empty(&self) -> bool {
        *self == Self::default()
    }

    /// The properties of `all` (in its order) a call passing `shown` must
    /// also pass: the first alternative's, every one of whose names is
    /// declared, where `shown` satisfies none; then the first others until
    /// `minProperties` is met; then the first one where a required form would
    /// otherwise be empty. Each choice takes the `plain` names first — those
    /// whose value names no generated type — so the call reads the same under
    /// every enum setting: Fern's file holding it is one file under both, and
    /// so is the ledger that accounts for crozier's (`RunsCancel` takes
    /// `thread_id` and `run_ids` over the enum `status`).
    #[must_use]
    pub fn extra<'a>(
        &self,
        all: &[&'a str],
        shown: &[&str],
        plain: &dyn Fn(&str) -> bool,
    ) -> Vec<&'a str> {
        let ordered: Vec<&'a str> = all
            .iter()
            .copied()
            .filter(|name| plain(name))
            .chain(all.iter().copied().filter(|name| !plain(name)))
            .collect();
        let mut out: Vec<&'a str> = Vec::new();
        let has = |out: &[&str], name: &str| shown.contains(&name) || out.contains(&name);
        if !self.arms.is_empty()
            && !self
                .arms
                .iter()
                .any(|arm| arm.iter().all(|name| has(&out, name)))
        {
            let declared = |arm: &&Vec<String>| arm.iter().all(|name| all.contains(&name.as_str()));
            if let Some(arm) = self
                .arms
                .iter()
                .filter(declared)
                .find(|arm| arm.iter().all(|name| plain(name)))
                .or_else(|| self.arms.iter().find(declared))
            {
                for name in all {
                    if arm.iter().any(|wanted| wanted == name) && !has(&out, name) {
                        out.push(name);
                    }
                }
            }
        }
        // A body lacking a name its `if` requires is held to its `else`.
        if let Some((condition, otherwise)) = self.otherwise.as_deref() {
            if !condition.iter().all(|name| has(&out, name))
                && otherwise.iter().all(|name| all.contains(&name.as_str()))
            {
                for name in all {
                    if otherwise.iter().any(|wanted| wanted == name) && !has(&out, name) {
                        out.push(name);
                    }
                }
            }
        }
        // A body holding no property its properties-only `if` names is held
        // to its `then`.
        if let Some((condition, then)) = self.absent_then.as_deref() {
            if condition.iter().all(|name| !has(&out, name))
                && then.iter().all(|name| all.contains(&name.as_str()))
            {
                for name in all {
                    if then.iter().any(|wanted| wanted == name) && !has(&out, name) {
                        out.push(name);
                    }
                }
            }
        }
        // Every name the complete schema requires is passed, so the body
        // holds it whatever the generated model makes optional.
        for name in all {
            if self
                .required
                .as_deref()
                .is_some_and(|required| required.iter().any(|wanted| wanted == name))
                && !has(&out, name)
            {
                out.push(name);
            }
        }
        for name in &ordered {
            if shown.len() + out.len() >= self.min_properties {
                break;
            }
            if !has(&out, name) {
                out.push(name);
            }
        }
        if self.non_empty && shown.is_empty() && out.is_empty() {
            out.extend(ordered.first().copied());
        }
        out
    }
}

/// The property the first alternative of `schema`'s `oneOf` takes so that no
/// other accepts the value, where every alternative is an open object
/// requiring nothing, which `{}` satisfies all at once (rd-alliance's
/// `PatchRelation` items): the first property of the first alternative that
/// every other declares with another `type` (`value`, a list there and a
/// string in the second). `None` where a discriminator chooses, or no
/// property separates them.
#[must_use]
pub fn separating_property(schema: &Schema, schemas: &IndexMap<String, Schema>) -> Option<String> {
    fn resolve<'s>(mut schema: &'s Schema, schemas: &'s IndexMap<String, Schema>) -> &'s Schema {
        for _ in 0..MAX_DEPTH {
            match schema
                .reference
                .as_deref()
                .and_then(|reference| reference.strip_prefix("#/components/schemas/"))
                .and_then(|key| schemas.get(key))
            {
                Some(target) => schema = target,
                None => break,
            }
        }
        schema
    }
    fn single_type(schema: &Schema) -> Option<&str> {
        match schema.ty.as_ref()? {
            crate::openapi::TypeField::Single(ty) => Some(ty.as_str()),
            crate::openapi::TypeField::Multiple(_) => None,
        }
    }
    if schema.discriminator.is_some() {
        return None;
    }
    let members: Vec<&Schema> = schema
        .one_of
        .as_ref()?
        .iter()
        .map(|member| resolve(member, schemas))
        .collect();
    let open = |member: &&Schema| {
        !member.properties.is_empty()
            && member.required.is_empty()
            && member.all_of.is_none()
            && member.one_of.is_none()
            && member.any_of.is_none()
            && !matches!(
                member.additional_properties,
                Some(crate::openapi::AdditionalProperties::Bool(false))
            )
    };
    let (first, others) = members.split_first()?;
    if others.is_empty() || !members.iter().all(open) {
        return None;
    }
    first.properties.iter().find_map(|(name, property)| {
        let own = single_type(resolve(property, schemas))?;
        others
            .iter()
            .all(|other| {
                other
                    .properties
                    .get(name)
                    .and_then(|theirs| single_type(resolve(theirs, schemas)))
                    .is_some_and(|theirs| {
                        theirs != own
                            && !matches!(
                                (own, theirs),
                                ("integer", "number") | ("number", "integer")
                            )
                    })
            })
            .then(|| name.clone())
    })
}

/// A `format` whose violation rejects a value; every other format is an
/// annotation here.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Format {
    /// RFC 3339 `full-date`.
    Date,
    /// RFC 3339 `date-time`.
    DateTime,
    /// RFC 3339 `full-time`.
    Time,
    /// RFC 4122's hyphenated UUID.
    Uuid,
    /// An address `local@domain`.
    Email,
    /// RFC 3986 `URI`.
    Uri,
    /// A dotted-quad IPv4 address.
    Ipv4,
    /// An IPv6 address.
    Ipv6,
    /// RFC 1123 host name.
    Hostname,
    /// An absolute `http`, `https` or `ftp` URL (`format: url`).
    Url,
    /// Base64-encoded octets (`format: byte`).
    Byte,
    /// An ISO 8601 duration (`format: duration`).
    Duration,
    /// The signed 32-bit integer range.
    Int32,
    /// The signed 64-bit integer range.
    Int64,
}

impl Format {
    /// Every format in scope.
    pub const ALL: [Format; 14] = [
        Format::Date,
        Format::DateTime,
        Format::Time,
        Format::Uuid,
        Format::Email,
        Format::Uri,
        Format::Ipv4,
        Format::Ipv6,
        Format::Hostname,
        Format::Url,
        Format::Byte,
        Format::Duration,
        Format::Int32,
        Format::Int64,
    ];

    /// The format as a schema spells it.
    #[must_use]
    pub fn as_str(self) -> &'static str {
        match self {
            Format::Date => "date",
            Format::DateTime => "date-time",
            Format::Time => "time",
            Format::Uuid => "uuid",
            Format::Email => "email",
            Format::Uri => "uri",
            Format::Ipv4 => "ipv4",
            Format::Ipv6 => "ipv6",
            Format::Hostname => "hostname",
            Format::Url => "url",
            Format::Byte => "byte",
            Format::Duration => "duration",
            Format::Int32 => "int32",
            Format::Int64 => "int64",
        }
    }

    /// The format in scope spelled `text`, if one is.
    #[must_use]
    pub fn parse(text: &str) -> Option<Self> {
        Self::ALL.into_iter().find(|format| format.as_str() == text)
    }
}

/// A finite number a numeric keyword bounds a value by.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Bound(f64);

impl Bound {
    /// `n` as a bound; `None` for an infinite or `NaN` one.
    #[must_use]
    pub fn new(n: f64) -> Option<Self> {
        n.is_finite().then_some(Self(n))
    }

    /// The bound.
    #[must_use]
    pub fn get(self) -> f64 {
        self.0
    }
}

/// A positive, finite `multipleOf` divisor.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Step(f64);

impl Step {
    /// `n` as a divisor; `None` for zero, a negative or a non-finite one.
    #[must_use]
    pub fn new(n: f64) -> Option<Self> {
        (n.is_finite() && n > 0.0).then_some(Self(n))
    }

    /// The divisor.
    #[must_use]
    pub fn get(self) -> f64 {
        self.0
    }
}

/// One in-scope validation keyword and its declared value.
#[derive(Debug, Clone, PartialEq)]
pub enum Keyword {
    /// `enum`: the value is one of these.
    Enum(Vec<Value>),
    /// `const`: the value is this one.
    Const(Value),
    /// `pattern`: an ECMA-262 regular expression a string matches somewhere.
    Pattern(String),
    /// `minLength`, in code points.
    MinLength(u64),
    /// `maxLength`, in code points.
    MaxLength(u64),
    /// `format`, one in scope.
    Format(Format),
    /// `minimum`, inclusive.
    Minimum(Bound),
    /// `maximum`, inclusive.
    Maximum(Bound),
    /// `exclusiveMinimum` (3.1's number, or 3.0's `true` beside `minimum`).
    ExclusiveMinimum(Bound),
    /// `exclusiveMaximum`, likewise.
    ExclusiveMaximum(Bound),
    /// `multipleOf`, positive.
    MultipleOf(Step),
    /// `minItems`.
    MinItems(u64),
    /// `maxItems`.
    MaxItems(u64),
    /// `oneOf` of this many alternatives, of which a value must satisfy
    /// exactly one ([`Alternatives`]).
    OneOf(u64),
    /// `anyOf` of this many alternatives, of which a value must satisfy at
    /// least one.
    AnyOf(u64),
    /// An `allOf` of objects, this many of whose parts are closed by
    /// `additionalProperties: false` and declare properties, which no object
    /// satisfies: one such part declares no property of a name the value
    /// must hold and another part declares
    /// ([`ValueConstraints::object_rejection`]).
    AllOf(u64),
    /// `uniqueItems: true`: no two items of the list are equal. Read only by
    /// the repair that drops a list's repeated items, never by a verdict.
    UniqueItems,
}

impl Keyword {
    /// Every keyword in scope, as a schema spells it.
    pub const NAMES: [&'static str; 17] = [
        "enum",
        "const",
        "pattern",
        "minLength",
        "maxLength",
        "format",
        "minimum",
        "maximum",
        "exclusiveMinimum",
        "exclusiveMaximum",
        "multipleOf",
        "minItems",
        "maxItems",
        "oneOf",
        "anyOf",
        "allOf",
        "uniqueItems",
    ];

    /// The keyword a `constraint` spelling names, as [`fmt::Display`] writes
    /// it; `None` for any other text.
    #[must_use]
    pub fn parse(text: &str) -> Option<Self> {
        let (name, value) = text.split_once('=')?;
        let number = || value.parse::<f64>().ok().filter(|n| n.is_finite());
        let count = || value.parse::<u64>().ok();
        Some(match name {
            "enum" => Keyword::Enum(serde_json::from_str(value).ok()?),
            "const" => Keyword::Const(serde_json::from_str(value).ok()?),
            "pattern" => Keyword::Pattern(value.to_owned()),
            "minLength" => Keyword::MinLength(count()?),
            "maxLength" => Keyword::MaxLength(count()?),
            "format" => Keyword::Format(Format::parse(value)?),
            "minimum" => Keyword::Minimum(Bound::new(number()?)?),
            "maximum" => Keyword::Maximum(Bound::new(number()?)?),
            "exclusiveMinimum" => Keyword::ExclusiveMinimum(Bound::new(number()?)?),
            "exclusiveMaximum" => Keyword::ExclusiveMaximum(Bound::new(number()?)?),
            "multipleOf" => Keyword::MultipleOf(Step::new(number()?)?),
            "minItems" => Keyword::MinItems(count()?),
            "maxItems" => Keyword::MaxItems(count()?),
            "oneOf" => Keyword::OneOf(count()?),
            "anyOf" => Keyword::AnyOf(count()?),
            "allOf" => Keyword::AllOf(count()?),
            "uniqueItems" if value == "true" => Keyword::UniqueItems,
            _ => return None,
        })
    }
}

impl fmt::Display for Keyword {
    /// The keyword as the inventory's `constraint` column spells it:
    /// `pattern=^(0|[1-9][0-9]*)$`, `minLength=7`, `enum=["a","b"]`.
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let number = |value: f64| {
            if value.fract() == 0.0 && value.abs() < 1e15 {
                format!("{value:.0}")
            } else {
                Value::from(value).to_string()
            }
        };
        match self {
            Keyword::Enum(values) => write!(f, "enum={}", Value::Array(values.clone())),
            Keyword::Const(value) => write!(f, "const={value}"),
            Keyword::Pattern(pattern) => write!(f, "pattern={pattern}"),
            Keyword::MinLength(n) => write!(f, "minLength={n}"),
            Keyword::MaxLength(n) => write!(f, "maxLength={n}"),
            Keyword::Format(format) => write!(f, "format={}", format.as_str()),
            Keyword::Minimum(n) => write!(f, "minimum={}", number(n.get())),
            Keyword::Maximum(n) => write!(f, "maximum={}", number(n.get())),
            Keyword::ExclusiveMinimum(n) => write!(f, "exclusiveMinimum={}", number(n.get())),
            Keyword::ExclusiveMaximum(n) => write!(f, "exclusiveMaximum={}", number(n.get())),
            Keyword::MultipleOf(n) => write!(f, "multipleOf={}", number(n.get())),
            Keyword::MinItems(n) => write!(f, "minItems={n}"),
            Keyword::MaxItems(n) => write!(f, "maxItems={n}"),
            Keyword::OneOf(n) => write!(f, "oneOf={n}"),
            Keyword::AnyOf(n) => write!(f, "anyOf={n}"),
            Keyword::AllOf(n) => write!(f, "allOf={n}"),
            Keyword::UniqueItems => write!(f, "uniqueItems=true"),
        }
    }
}

/// How one keyword reads one value.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum Reading {
    /// The keyword does not apply to the value's type, or it holds.
    Admits,
    /// The keyword rejects the value.
    Rejects,
    /// crozier cannot decide: a pattern it cannot compile.
    Undecided,
}

impl Keyword {
    /// How this keyword reads `value`, by JSON Schema's rules: each keyword
    /// applies only to instances of its own type.
    fn read(&self, value: &Value) -> Reading {
        let admits = |holds: bool| {
            if holds {
                Reading::Admits
            } else {
                Reading::Rejects
            }
        };
        match (self, value) {
            (Keyword::Enum(values), _) => admits(values.iter().any(|item| json_equal(item, value))),
            (Keyword::Const(constant), _) => admits(json_equal(constant, value)),
            (Keyword::Pattern(pattern), Value::String(text)) => {
                match crate::ir::string_keywords_admit(text, None, None, Some(pattern), None, None)
                {
                    Some(holds) => admits(holds),
                    None => Reading::Undecided,
                }
            }
            (Keyword::MinLength(n), Value::String(text)) => admits(
                crate::ir::string_keywords_admit(text, None, None, None, Some(*n), None)
                    .unwrap_or(true),
            ),
            (Keyword::MaxLength(n), Value::String(text)) => admits(
                crate::ir::string_keywords_admit(text, None, None, None, None, Some(*n))
                    .unwrap_or(true),
            ),
            (Keyword::Format(format), Value::String(text)) => admits(format_admits(*format, text)),
            (Keyword::Format(format), Value::Number(number)) => match format {
                Format::Int32 => admits(number.as_i64().is_some_and(|n| i32::try_from(n).is_ok())),
                // A literal past the signed 64-bit range reads as a `u64`, or
                // as a double where it fits neither; one inside reads as `i64`.
                Format::Int64 => admits(
                    number.is_i64()
                        || number
                            .as_f64()
                            .is_some_and(|n| n.fract() != 0.0 && n.abs() < 2f64.powi(63)),
                ),
                _ => Reading::Admits,
            },
            (Keyword::Minimum(bound), Value::Number(n)) => {
                admits(n.as_f64().is_some_and(|n| n >= bound.get()))
            }
            (Keyword::Maximum(bound), Value::Number(n)) => {
                admits(n.as_f64().is_some_and(|n| n <= bound.get()))
            }
            (Keyword::ExclusiveMinimum(bound), Value::Number(n)) => {
                admits(n.as_f64().is_some_and(|n| n > bound.get()))
            }
            (Keyword::ExclusiveMaximum(bound), Value::Number(n)) => {
                admits(n.as_f64().is_some_and(|n| n < bound.get()))
            }
            (Keyword::MultipleOf(step), Value::Number(n)) => {
                admits(n.as_f64().is_some_and(|n| is_multiple(n, step.get())))
            }
            (Keyword::MinItems(n), Value::Array(items)) => admits(items.len() as u64 >= *n),
            (Keyword::MaxItems(n), Value::Array(items)) => admits(items.len() as u64 <= *n),
            _ => Reading::Admits,
        }
    }
}

/// JSON Schema equality: numbers compare by value — integers exactly, so `1`
/// equals `1.0` and no two integers past 2^53 are confused — and arrays and
/// objects by their members' equality.
fn json_equal(left: &Value, right: &Value) -> bool {
    let integer = |n: &serde_json::Number| {
        n.as_i64()
            .map(i128::from)
            .or_else(|| n.as_u64().map(i128::from))
    };
    match (left, right) {
        (Value::Number(a), Value::Number(b)) => match (integer(a), integer(b)) {
            (Some(a), Some(b)) => a == b,
            _ => a.as_f64() == b.as_f64(),
        },
        (Value::Array(a), Value::Array(b)) => {
            a.len() == b.len() && a.iter().zip(b).all(|(a, b)| json_equal(a, b))
        }
        (Value::Object(a), Value::Object(b)) => {
            a.len() == b.len()
                && a.iter()
                    .all(|(key, value)| b.get(key).is_some_and(|other| json_equal(value, other)))
        }
        _ => left == right,
    }
}

/// Whether `value` is an integer multiple of `step`, to a relative tolerance
/// that absorbs binary floating point (`0.3` is a multiple of `0.1`).
fn is_multiple(value: f64, step: f64) -> bool {
    if step <= 0.0 || !step.is_finite() || !value.is_finite() {
        return true;
    }
    let quotient = value / step;
    (quotient - quotient.round()).abs() <= 1e-9 * quotient.abs().max(1.0)
}

/// What the in-scope keywords say about one value.
#[derive(Debug, Clone, PartialEq)]
pub enum Verdict {
    /// Every keyword admits the value, and nothing out of view could reject it.
    Accepted,
    /// This keyword, the first in declaration order, rejects it.
    Rejected(Keyword),
    /// No keyword in view rejects it, but crozier cannot decide all of them:
    /// this keyword (a pattern it cannot compile), or, with none, a
    /// composition load normalization discarded whose constraints still bind.
    Undecided(Option<Keyword>),
}

/// The in-scope keywords of the schema one worked-example value documents,
/// and the values that schema declares for itself.
#[derive(Debug, Clone, Default, PartialEq)]
pub struct ValueConstraints {
    /// Every keyword the value must satisfy: the node's own, its `$ref`
    /// target's and its `allOf` members', in that order.
    pub keywords: Vec<Keyword>,
    /// The keywords of an array's items.
    pub items: Option<Box<ValueConstraints>>,
    /// The keywords of a map's values (`additionalProperties`).
    pub values: Option<Box<ValueConstraints>>,
    /// The examples the document declares for the value, in preference order:
    /// a parameter's own, then its schema's `example`, then its `examples`.
    pub examples: Vec<Value>,
    /// The schema's declared `default`.
    pub default: Option<Value>,
    /// Whether an array declares `uniqueItems: true`. Out of scope as a
    /// keyword that rejects a value, it still bounds a repair: crozier never
    /// pads such an array with an item it already holds.
    pub unique_items: bool,
    /// Whether an in-scope keyword may bind the value out of view: behind a
    /// reference that does not resolve, or past the depth followed. A value
    /// can still be rejected, but never accepted, by an incomplete view.
    pub incomplete: bool,
    /// The values a `not` of nothing but an `enum` or `const` (beside a
    /// `type` and annotations) excludes. Out of scope as a keyword that
    /// rejects a value, it still counts toward proving that a schema accepts
    /// nothing ([`Self::admits_nothing`]).
    pub excluded: Vec<Value>,
    /// The value the schema's own shape builds where Fern writes none, an
    /// empty list's: see [`seed_of`].
    pub seed: Option<Value>,
    /// Each `oneOf` or `anyOf` of scalar alternatives the value must satisfy:
    /// see [`Alternatives`].
    pub alternatives: Vec<Alternatives>,
    /// The names the value must hold, where it is an object: the node's own
    /// `required`, its `$ref` target's and its `allOf` members'.
    pub required: Vec<String>,
    /// Each part of the value's schema (the node, its `$ref` target, an
    /// `allOf` member) that `additionalProperties: false` closes, with the
    /// names it declares itself: the only names an object may hold.
    pub closed_parts: Vec<ObjectShape>,
    /// The names the node, its `$ref` target and its `allOf` members declare
    /// as `properties`, where it is an object.
    pub declared: Vec<String>,
}

/// A `oneOf` or `anyOf` whose every member is decidable here: a schema,
/// through resolvable `$ref`s, that composes no further alternatives and
/// declares no `not` or `if`; a member with no `type` admits every kind. It reads only a scalar value
/// (a string, number, boolean or null) and only where some member's type
/// admits that value's kind; a value of a kind no member declares is the type
/// layer's concern, not this keyword's.
#[derive(Debug, Clone, PartialEq)]
pub struct Alternatives {
    /// Whether a value must satisfy exactly one member (`oneOf`) or at least
    /// one (`anyOf`).
    pub composition: Composition,
    /// The members, in order.
    pub members: Vec<Member>,
    /// Whether a `discriminator` names the member a value is.
    pub discriminated: bool,
}

/// One member of an [`Alternatives`].
#[derive(Debug, Clone, PartialEq)]
pub struct Member {
    /// Its JSON types (`None` for any).
    pub types: Option<Vec<String>>,
    /// Its in-scope keywords.
    pub constraints: ValueConstraints,
    /// Its object shape, where it is an object.
    pub shape: Option<ObjectShape>,
}

/// A scalar JSON type a property's natural value has.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ScalarKind {
    /// `string`.
    String,
    /// `number`.
    Number,
    /// `integer`.
    Integer,
    /// `boolean`.
    Boolean,
}

/// What a property's natural value is: a scalar's JSON type, or else its
/// whole declaration (an object's, an array's, a `$ref`), which a value
/// natural to one declaration need not satisfy unless the other is the same.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Natural {
    /// A scalar, by its JSON type.
    Scalar(ScalarKind),
    /// Any other declaration, as debug-rendered.
    Declaration(String),
}

/// What an object schema demands of the names an object holds: the
/// properties it requires and declares (its own and its `allOf` members'),
/// and whether `additionalProperties: false` closes it.
#[derive(Debug, Clone, PartialEq)]
pub struct ObjectShape {
    /// The names a value must hold.
    pub required: Vec<String>,
    /// The names the schema declares.
    pub properties: Vec<String>,
    /// Whether no other name is allowed.
    pub closed: bool,
    /// The values a property's own `enum` or `const` allows it, by name.
    pub tags: Vec<(String, Vec<Value>)>,
    /// What a property's natural value is, by name.
    pub types: Vec<(String, Natural)>,
}

/// Whether `key`, as a worked example spells it (the wire name, or a Python
/// spelling of it), is the wire name `name`.
fn names_key(name: &str, key: &str) -> bool {
    name == key
        || crate::naming::field_name(name) == key
        || crate::naming::model_field_name(name) == key
        || crate::naming::request_field_name(name) == key
}

impl ObjectShape {
    /// The shape of `schema`, through `$ref`s into `schemas`, where it is an
    /// object: `type: object`, or untyped and declaring properties.
    fn of(schema: &Schema, schemas: &IndexMap<String, Schema>) -> Option<Self> {
        let schema = resolved_schema(schema, schemas)?;
        let typed_object = match &schema.ty {
            Some(crate::openapi::TypeField::Single(ty)) => ty == "object",
            Some(crate::openapi::TypeField::Multiple(types)) => {
                types.iter().any(|ty| ty == "object")
            }
            None => schema.properties.declared() || schema.all_of.is_some(),
        };
        if !typed_object
            || schema.one_of.is_some()
            || schema.any_of.is_some()
            || schema.not_schema.is_some()
            || schema.conditional.is_some()
        {
            return None;
        }
        let mut shape = Self {
            required: Vec::new(),
            properties: Vec::new(),
            tags: Vec::new(),
            types: Vec::new(),
            closed: matches!(
                schema.additional_properties,
                Some(crate::openapi::AdditionalProperties::Bool(false))
            ),
        };
        shape.absorb(schema, schemas, 0)?;
        Some(shape)
    }

    fn absorb(
        &mut self,
        schema: &Schema,
        schemas: &IndexMap<String, Schema>,
        depth: usize,
    ) -> Option<()> {
        if depth > MAX_DEPTH {
            return None;
        }
        let schema = resolved_schema(schema, schemas)?;
        self.required.extend(schema.required.iter().cloned());
        self.properties.extend(schema.properties.keys().cloned());
        for (name, declared) in &schema.properties {
            let Some(property) = resolved_schema(declared, schemas) else {
                continue;
            };
            let allowed: Option<Vec<Value>> = property
                .const_value
                .clone()
                .map(|value| vec![value])
                .or_else(|| property.enum_values.clone());
            if let Some(allowed) = allowed {
                self.tags.push((name.clone(), allowed));
            }
            let natural = match property
                .ty
                .as_ref()
                .and_then(crate::openapi::TypeField::primary)
            {
                Some("string") => Natural::Scalar(ScalarKind::String),
                Some("number") => Natural::Scalar(ScalarKind::Number),
                Some("integer") => Natural::Scalar(ScalarKind::Integer),
                Some("boolean") => Natural::Scalar(ScalarKind::Boolean),
                _ => Natural::Declaration(format!("{declared:?}")),
            };
            self.types.push((name.clone(), natural));
        }
        for member in schema.all_of.iter().flatten() {
            self.absorb(member, schemas, depth + 1)?;
        }
        Some(())
    }

    /// Whether every object this shape (`self`) accepts with natural values
    /// `other` accepts too — a scalar property's own keywords aside: `other`
    /// is open, every name it requires `self` requires, and every name both
    /// declare — the names a natural object of `self` may hold — `self`
    /// declares alike (the same scalar type, or the same declaration
    /// otherwise) and, where `other` tags it with an `enum` or `const`, tags
    /// with values `other` allows.
    #[must_use]
    pub fn subsumed_by(&self, other: &ObjectShape) -> bool {
        !other.closed
            && other
                .required
                .iter()
                .all(|name| self.required.contains(name))
            && other.types.iter().all(|(name, ty)| {
                !self.properties.contains(name)
                    || self
                        .types
                        .iter()
                        .any(|(own, mine)| own == name && mine == ty)
            })
            && other.tags.iter().all(|(name, allowed)| {
                !self.properties.contains(name)
                    || self.tags.iter().any(|(own, mine)| {
                        own == name
                            && mine
                                .iter()
                                .all(|value| allowed.iter().any(|other| json_equal(value, other)))
                    })
            })
    }

    /// Whether an object holding exactly the names `keys` satisfies this
    /// shape: it holds every required name, and only declared ones where the
    /// shape is closed.
    #[must_use]
    pub fn accepts(&self, keys: &[String]) -> bool {
        self.required
            .iter()
            .all(|name| keys.iter().any(|key| names_key(name, key)))
            && (!self.closed
                || keys
                    .iter()
                    .all(|key| self.properties.iter().any(|name| names_key(name, key))))
    }
}

/// `schema` with its `$ref`s followed into `schemas`; `None` where one does
/// not resolve.
fn resolved_schema<'s>(
    mut schema: &'s Schema,
    schemas: &'s IndexMap<String, Schema>,
) -> Option<&'s Schema> {
    for _ in 0..MAX_DEPTH {
        let Some(reference) = &schema.reference else {
            return Some(schema);
        };
        schema = reference
            .strip_prefix("#/components/schemas/")
            .and_then(|key| schemas.get(key))?;
    }
    None
}

/// The names an object written as a worked-example value holds: a
/// construction's keyword arguments (`Name(a=1, b=[2])`) or a dict's keys
/// (`{"a": 1}`), read at the top level; `None` for any other text.
#[must_use]
pub fn object_keys(text: &str) -> Option<Vec<String>> {
    let text = text.trim();
    let (inner, call) = if let Some(rest) = text.strip_prefix('{') {
        (rest.strip_suffix('}')?, false)
    } else {
        let open = text.find('(')?;
        let name = &text[..open];
        if name.is_empty()
            || !name
                .chars()
                .all(|c| c.is_ascii_alphanumeric() || c == '_' || c == '.')
        {
            return None;
        }
        (text[open + 1..].strip_suffix(')')?, true)
    };
    let mut keys = Vec::new();
    let mut depth = 0usize;
    let mut quote: Option<char> = None;
    let mut escaped = false;
    let mut start = 0usize;
    let mut pieces = Vec::new();
    for (index, c) in inner.char_indices() {
        if let Some(delimiter) = quote {
            if escaped {
                escaped = false;
            } else if c == '\\' {
                escaped = true;
            } else if c == delimiter {
                quote = None;
            }
            continue;
        }
        match c {
            '"' | '\'' => quote = Some(c),
            '(' | '[' | '{' => depth += 1,
            ')' | ']' | '}' => depth = depth.checked_sub(1)?,
            ',' if depth == 0 => {
                pieces.push(&inner[start..index]);
                start = index + 1;
            }
            _ => {}
        }
    }
    if depth != 0 || quote.is_some() {
        return None;
    }
    pieces.push(&inner[start..]);
    for piece in pieces
        .into_iter()
        .map(str::trim)
        .filter(|piece| !piece.is_empty())
    {
        if call {
            let (name, _) = piece.split_once('=')?;
            let name = name.trim();
            if name.is_empty() || !name.chars().all(|c| c.is_ascii_alphanumeric() || c == '_') {
                return None;
            }
            keys.push(name.to_owned());
        } else {
            let rest = piece.strip_prefix('"')?;
            let end = rest.find('"')?;
            keys.push(rest[..end].to_owned());
        }
    }
    Some(keys)
}

/// Whether `schema` is a `oneOf` or `anyOf` every member of which is, through
/// `$ref`s into `schemas`, an object: `type: object`, or untyped and
/// declaring properties or an `allOf`.
fn composes_only_objects(schema: &Schema, schemas: &IndexMap<String, Schema>) -> bool {
    let Some(members) = schema.one_of.as_ref().or(schema.any_of.as_ref()) else {
        return false;
    };
    !members.is_empty()
        && schema
            .ty
            .as_ref()
            .is_none_or(|ty| ty.primary() == Some("object"))
        && members.iter().all(|member| {
            resolved_schema(member, schemas).is_some_and(|member| match &member.ty {
                Some(ty) => ty.primary() == Some("object"),
                None => member.properties.declared() || member.all_of.is_some(),
            })
        })
}

impl Alternatives {
    /// The alternatives `schema` composes, where every member is decidable.
    fn of(schema: &Schema, schemas: &IndexMap<String, Schema>, depth: usize) -> Option<Self> {
        let (composition, members) = match (
            &schema.one_of,
            &schema.any_of,
            &schema.discarded_one_of_any_of,
        ) {
            (Some(members), None, _) => (Composition::OneOf, members),
            (None, Some(members), _) => (Composition::AnyOf, members),
            (None, None, Some((composition, members))) => (*composition, members),
            _ => return None,
        };
        if members.is_empty() {
            return None;
        }
        let members = members
            .iter()
            .map(|raw| {
                let shape = ObjectShape::of(raw, schemas);
                let mut member = raw;
                for _ in 0..MAX_DEPTH {
                    let Some(reference) = &member.reference else {
                        break;
                    };
                    member = reference
                        .strip_prefix("#/components/schemas/")
                        .and_then(|key| schemas.get(key))?;
                }
                // A member composing only objects (vocode's `voice`, a uuid
                // string beside a discriminated `oneOf` of voice configs)
                // admits no scalar, which is all this composition reads.
                if member.reference.is_none() && composes_only_objects(member, schemas) {
                    return Some(Member {
                        types: Some(vec!["object".to_string()]),
                        constraints: ValueConstraints::default(),
                        shape,
                    });
                }
                if member.reference.is_some()
                    || member.one_of.is_some()
                    || member.any_of.is_some()
                    || member.discarded_one_of_any_of.is_some()
                    || member.not_schema.is_some()
                    || member.conditional.is_some()
                {
                    return None;
                }
                let declared_types = |schema: &Schema| match &schema.ty {
                    Some(crate::openapi::TypeField::Single(ty)) => Some(vec![ty.clone()]),
                    Some(crate::openapi::TypeField::Multiple(types)) => Some(types.clone()),
                    None => None,
                };
                // An untyped member that annotates one `$ref` has its target's
                // types: PeerTube's `videoId` offers `oneOf` a described
                // `allOf: [$ref UUIDv4]` and a described `allOf: [$ref id]`, and
                // a uuid string satisfies the first alone.
                let mut types: Option<Vec<String>> = declared_types(member).or_else(|| {
                    let [only] = member.all_of.as_deref()? else {
                        return None;
                    };
                    let key = only
                        .reference
                        .as_deref()?
                        .strip_prefix("#/components/schemas/")?;
                    declared_types(schemas.get(key)?)
                });
                if member.nullable == Some(true) {
                    if let Some(types) = types.as_mut() {
                        types.push("null".to_string());
                    }
                }
                let mut constraints = ValueConstraints::default();
                constraints.collect(member, schemas, depth + 1);
                (!constraints.incomplete).then_some(Member {
                    types,
                    constraints,
                    shape,
                })
            })
            .collect::<Option<Vec<_>>>()?;
        Some(Self {
            composition,
            members,
            discriminated: schema.discriminator.is_some(),
        })
    }

    /// The keyword this composition rejects `value` by, `None` where it
    /// accepts it or does not read it, and `Err` where a member cannot decide.
    fn read(&self, value: &Value) -> Result<Option<Keyword>, ()> {
        if value.is_array() || value.is_object() {
            return Ok(None);
        }
        let kind_admitted = |types: &Option<Vec<String>>| {
            types
                .as_ref()
                .is_none_or(|types| types.iter().any(|ty| json_type_admits(ty, value)))
        };
        if !self
            .members
            .iter()
            .any(|member| kind_admitted(&member.types))
        {
            return Ok(None);
        }
        let mut matched = 0usize;
        for member in &self.members {
            if !kind_admitted(&member.types) {
                continue;
            }
            match member.constraints.verdict(value) {
                Verdict::Accepted => matched += 1,
                Verdict::Rejected(_) => {}
                Verdict::Undecided(_) => return Err(()),
            }
        }
        let count = self.members.len() as u64;
        Ok(match self.composition {
            Composition::OneOf if matched != 1 => Some(Keyword::OneOf(count)),
            Composition::AnyOf if matched == 0 => Some(Keyword::AnyOf(count)),
            _ => None,
        })
    }

    /// Values of `fern`'s kind built from the members, in member order: each
    /// member's declared examples and default, its repair of `fern`, and a
    /// `"string"`, `1` or `1.1` of its type repaired by its keywords.
    fn candidates(&self, fern: &Value) -> Vec<Value> {
        let mut out = Vec::new();
        for Member {
            types, constraints, ..
        } in &self.members
        {
            out.extend(constraints.examples.iter().cloned());
            out.extend(constraints.default.iter().cloned());
            let mut seeds = vec![fern.clone()];
            for ty in types.iter().flatten() {
                match ty.as_str() {
                    "string" => seeds.push(Value::from("string")),
                    "integer" => seeds.push(Value::from(1)),
                    "number" => seeds.push(Value::from(1.1)),
                    _ => {}
                }
            }
            for seed in seeds {
                if constraints.verdict(&seed) == Verdict::Accepted {
                    out.push(seed);
                } else if let Some(built) = constraints.construct(&seed) {
                    out.push(built);
                }
            }
        }
        out
    }
}

/// How deep a `$ref`/`allOf` chain is followed before the rest is treated as
/// out of view.
const MAX_DEPTH: usize = 16;

impl ValueConstraints {
    /// The constraints of `schema`, whose `$ref`s name `schemas`, or `None`
    /// when it declares no in-scope keyword at any depth an example reaches.
    #[must_use]
    pub fn of(schema: &Schema, schemas: &IndexMap<String, Schema>) -> Option<Box<Self>> {
        let mut constraints = Self::default();
        constraints.collect(schema, schemas, 0);
        constraints.has_keywords().then(|| Box::new(constraints))
    }

    /// [`Self::of`] for a parameter, whose own `example` precedes its schema's.
    #[must_use]
    pub fn of_parameter(parameter: &crate::openapi::Parameter, doc: &OpenApi) -> Option<Box<Self>> {
        let mut constraints = Self::of(parameter.schema.as_ref()?, &doc.components.schemas)?;
        if let Some(example) = &parameter.example {
            constraints.examples.insert(0, example.clone());
        }
        Some(constraints)
    }

    /// These constraints as a list's length reads them: without its items' or
    /// map values' own, which a list of placeholder items is not checked
    /// against.
    #[must_use]
    pub fn list_view(&self) -> Self {
        Self {
            items: None,
            values: None,
            ..self.clone()
        }
    }

    /// [`Self::of`] where the components may be out of view: `None` then.
    #[must_use]
    pub fn of_in(schema: &Schema, schemas: Option<&IndexMap<String, Schema>>) -> Option<Box<Self>> {
        Self::of(schema, schemas?)
    }

    /// [`Self::of_parameter`] for a query parameter read through `schema`, the
    /// one its other readings take (a one-or-many composition's array).
    #[must_use]
    pub fn of_query_parameter(
        parameter: &crate::openapi::Parameter,
        schema: Option<&Schema>,
        doc: &OpenApi,
    ) -> Option<Box<Self>> {
        let mut constraints = Self::of(schema?, &doc.components.schemas)?;
        constraints
            .examples
            .splice(0..0, parameter.example.iter().cloned());
        Some(constraints)
    }

    /// Whether any keyword applies anywhere a value reaches.
    fn has_keywords(&self) -> bool {
        !self.keywords.is_empty()
            || !self.alternatives.is_empty()
            || self.closed_conflict()
            || self.unique_items
            || self
                .items
                .as_ref()
                .is_some_and(|items| items.has_keywords())
            || self
                .values
                .as_ref()
                .is_some_and(|values| values.has_keywords())
    }

    fn collect(&mut self, schema: &Schema, schemas: &IndexMap<String, Schema>, depth: usize) {
        if depth > MAX_DEPTH {
            self.incomplete = true;
            return;
        }
        if depth == 0 || self.examples.is_empty() {
            self.examples.extend(schema.example.iter().cloned());
            self.examples.extend(schema.examples.iter().cloned());
        }
        if self.default.is_none() {
            self.default.clone_from(&schema.default);
        }
        // `oneOf`, `anyOf`, `not` and the conditional applicators are keywords
        // out of scope, which neither reject nor block a repair; an `allOf`
        // load normalization discarded is still read, below.
        self.incomplete |= schema.unresolved_reference();
        let own = own_keywords(schema);
        // Only a list that must hold items needs one where Fern writes none.
        if self.seed.is_none()
            && own
                .iter()
                .any(|keyword| matches!(keyword, Keyword::MinItems(n) if *n > 0))
        {
            self.seed = seed_of(schema, schemas, depth);
        }
        self.keywords.extend(own);
        if let Some(alternatives) = Alternatives::of(schema, schemas, depth) {
            self.alternatives.push(alternatives);
        }
        self.excluded.extend(excluded_values(schema));
        self.required.extend(schema.required.iter().cloned());
        self.declared.extend(schema.properties.keys().cloned());
        if matches!(
            schema.additional_properties,
            Some(crate::openapi::AdditionalProperties::Bool(false))
        ) && schema.pattern_properties.is_none()
        {
            self.closed_parts.push(ObjectShape {
                required: schema.required.iter().cloned().collect(),
                properties: schema.properties.keys().cloned().collect(),
                closed: true,
                tags: Vec::new(),
                types: Vec::new(),
            });
        }
        self.unique_items |= schema.unique_items == Some(true);
        if let Some(items) = &schema.items {
            let mut inner = self.items.take().map_or_else(Self::default, |boxed| *boxed);
            inner.collect(items, schemas, depth + 1);
            self.items = Some(Box::new(inner));
        }
        if let Some(crate::openapi::AdditionalProperties::Schema(values)) =
            &schema.additional_properties
        {
            let mut inner = self
                .values
                .take()
                .map_or_else(Self::default, |boxed| *boxed);
            inner.collect(values, schemas, depth + 1);
            self.values = Some(Box::new(inner));
        }
        if let Some(reference) = &schema.reference {
            match reference
                .strip_prefix("#/components/schemas/")
                .and_then(|key| schemas.get(key))
            {
                Some(target) => self.collect(target, schemas, depth + 1),
                None => self.incomplete = true,
            }
        }
        for member in schema
            .all_of
            .iter()
            .chain(&schema.discarded_all_of)
            .flatten()
        {
            self.collect(member, schemas, depth + 1);
        }
    }

    /// The closed parts of the value's schema that declare properties of
    /// their own; a closed part declaring none is read as closing the names
    /// its `allOf` siblings declare, as Benchling's `OligoCreate` is written.
    fn declaring_closed_parts(&self) -> impl Iterator<Item = &ObjectShape> {
        self.closed_parts
            .iter()
            .filter(|part| !part.properties.is_empty())
    }

    /// Whether some name the value must hold, declared by one part of its
    /// schema, is one a closed part declaring others does not declare, so
    /// that no object satisfies the schema: AssemblyAI's `TranscriptParams`
    /// is the `allOf` of a closed `TranscriptOptionalParams` and a closed
    /// part requiring `audio_url`. A required name no part declares is no
    /// conflict between parts, and not counted.
    fn closed_conflict(&self) -> bool {
        self.declaring_closed_parts().any(|part| {
            self.required
                .iter()
                .any(|name| !part.properties.contains(name) && self.declared.contains(name))
        })
    }

    /// The keyword by which this schema rejects every object: an `allOf`
    /// whose closed part declares no property of a name the value must hold,
    /// or an undiscriminated `oneOf` of objects each of whose members accepts
    /// only objects another, open member also accepts — it requires no name
    /// the member does not, and its tags allow the member's values — so no
    /// object matches exactly one (Palo Alto's `Lifetime`, four open objects
    /// requiring nothing, takes `{"seconds": 180}` as each of them). A value
    /// breaking a property's type in one member alone is no example, and is
    /// not counted. `None` otherwise: some object matches one member, and a
    /// value that matches several is a construction to choose again.
    #[must_use]
    pub fn object_rejection(&self) -> Option<Keyword> {
        if self.closed_conflict() {
            return Some(Keyword::AllOf(self.declaring_closed_parts().count() as u64));
        }
        self.alternatives.iter().find_map(|alternatives| {
            let shapes: Vec<&ObjectShape> = alternatives
                .members
                .iter()
                .filter_map(|member| member.shape.as_ref())
                .collect();
            (alternatives.composition == Composition::OneOf
                && !alternatives.discriminated
                && shapes.len() > 1
                && shapes.len() == alternatives.members.len()
                && shapes.iter().enumerate().all(|(index, shape)| {
                    shapes
                        .iter()
                        .enumerate()
                        .any(|(other, sibling)| other != index && shape.subsumed_by(sibling))
                }))
            .then(|| Keyword::OneOf(alternatives.members.len() as u64))
        })
    }

    /// What the keywords say about `value`.
    #[must_use]
    pub fn verdict(&self, value: &Value) -> Verdict {
        let mut undecided: Option<Option<Keyword>> = self.incomplete.then_some(None);
        let mut note = |found: Option<Keyword>| {
            if !matches!(undecided, Some(Some(_))) {
                undecided = Some(found);
            }
        };
        for keyword in &self.keywords {
            match keyword.read(value) {
                Reading::Rejects => return Verdict::Rejected(keyword.clone()),
                Reading::Undecided => note(Some(keyword.clone())),
                Reading::Admits => {}
            }
        }
        for alternatives in &self.alternatives {
            match alternatives.read(value) {
                Ok(Some(keyword)) => return Verdict::Rejected(keyword),
                Ok(None) => {}
                Err(()) => note(None),
            }
        }
        let nested = match (value, &self.items, &self.values) {
            (Value::Array(values), Some(items), _) => {
                values.iter().map(|v| (v, &**items)).collect()
            }
            (Value::Object(entries), _, Some(inner)) => {
                entries.values().map(|v| (v, &**inner)).collect()
            }
            _ => Vec::new(),
        };
        for (item, constraints) in nested {
            match constraints.verdict(item) {
                Verdict::Accepted => {}
                Verdict::Undecided(found) => note(found),
                rejected @ Verdict::Rejected(_) => return rejected,
            }
        }
        match undecided {
            Some(found) => Verdict::Undecided(found),
            None => Verdict::Accepted,
        }
    }

    /// The value crozier writes where Fern writes `fern`, which these keywords
    /// reject: the first declared example they accept, else the declared
    /// `default` when they accept it, else a value constructed to satisfy
    /// every keyword. `None` when none of those exists or can be decided.
    #[must_use]
    pub fn choose(&self, fern: &Value) -> Option<Choice> {
        let accepted = |candidate: &Value| {
            same_kind(candidate, fern) && self.verdict(candidate) == Verdict::Accepted
        };
        if let Some(example) = self.examples.iter().find(|example| accepted(example)) {
            return Some(Choice::Example(example.clone()));
        }
        if let Some(default) = self.default.as_ref().filter(|default| accepted(default)) {
            return Some(Choice::Default(default.clone()));
        }
        if let Some(built) = self.construct(fern).filter(|value| accepted(value)) {
            return Some(Choice::Constructed(built));
        }
        self.alternatives
            .iter()
            .flat_map(|alternatives| alternatives.candidates(fern))
            .find(|candidate| accepted(candidate))
            .map(Choice::Constructed)
    }

    /// Whether these keywords provably accept no value of `kind`'s JSON kind:
    /// the view is complete, an `enum` or `const` names the only values
    /// allowed, and every one of them of that kind (there may be none) is
    /// rejected by a keyword in scope or excluded by a `not`. An integer
    /// schema whose `enum` lists only strings accepts no number.
    #[must_use]
    pub fn admits_nothing(&self, kind: &Value) -> bool {
        if self.incomplete {
            return false;
        }
        let Some(allowed) = self.keywords.iter().find_map(|keyword| match keyword {
            Keyword::Enum(values) => Some(values.clone()),
            Keyword::Const(value) => Some(vec![value.clone()]),
            _ => None,
        }) else {
            return false;
        };
        !allowed.iter().any(|value| {
            same_kind(value, kind)
                && self.verdict(value) == Verdict::Accepted
                && !self
                    .excluded
                    .iter()
                    .any(|excluded| json_equal(excluded, value))
        })
    }

    /// The items crozier writes into an empty list these keywords reject,
    /// Fern's where it can write no item: the schema's [`Self::seed`], when it
    /// is a list these keywords, its items' included, accept. `None` where the
    /// schema builds no such list.
    #[must_use]
    pub fn seeded_items(&self) -> Option<Vec<Value>> {
        match &self.seed {
            Some(Value::Array(items))
                if !items.is_empty()
                    && self.verdict(&Value::Array(items.clone())) == Verdict::Accepted =>
            {
                Some(items.clone())
            }
            _ => None,
        }
    }

    /// The items of an empty list whose schema is an `anyOf` or `oneOf` of
    /// tuples, every member of which rejects the empty list (rs-server's
    /// `bbox` item, a 4- or 6-number `prefixItems` tuple): the first
    /// member's minimal tuple, the items its own shape builds, where the
    /// whole schema accepts it; with the keyword by which that member
    /// rejects the empty list.
    #[must_use]
    pub fn alternative_seeds(&self) -> Option<(Vec<Value>, Keyword)> {
        let empty = Value::Array(Vec::new());
        self.alternatives.iter().find_map(|alternatives| {
            let arrays: Vec<&ValueConstraints> = alternatives
                .members
                .iter()
                .filter(|member| {
                    member
                        .types
                        .as_ref()
                        .is_some_and(|types| types.iter().all(|ty| ty == "array"))
                })
                .map(|member| &member.constraints)
                .collect();
            if arrays.is_empty() || arrays.len() != alternatives.members.len() {
                return None;
            }
            let rejections: Vec<Keyword> = arrays
                .iter()
                .filter_map(|member| match member.list_view().verdict(&empty) {
                    Verdict::Rejected(keyword) => Some(keyword),
                    _ => None,
                })
                .collect();
            if rejections.len() != arrays.len() {
                return None;
            }
            let seeds = arrays[0].seeded_items()?;
            (self.verdict(&Value::Array(seeds.clone())) == Verdict::Accepted)
                .then(|| (seeds, rejections[0].clone()))
        })
    }

    /// A value of `fern`'s kind built to satisfy every keyword.
    fn construct(&self, fern: &Value) -> Option<Value> {
        match fern {
            Value::String(name) => self.construct_string(name),
            Value::Number(number) => self.construct_number(number),
            Value::Array(items) => self.construct_array(items),
            _ => None,
        }
    }

    fn construct_string(&self, name: &str) -> Option<Value> {
        let accepts =
            |text: &str| self.verdict(&Value::String(text.to_owned())) == Verdict::Accepted;
        let mut candidates: Vec<String> = Vec::new();
        for keyword in &self.keywords {
            match keyword {
                Keyword::Const(Value::String(value)) => candidates.push(value.clone()),
                Keyword::Enum(values) => {
                    candidates.extend(values.iter().filter_map(Value::as_str).map(str::to_owned))
                }
                _ => {}
            }
        }
        for keyword in &self.keywords {
            if let Keyword::Format(format) = keyword {
                candidates.extend(format_sample(*format).map(str::to_owned));
            }
        }
        if let Some(found) = candidates.iter().find(|candidate| accepts(candidate)) {
            return Some(Value::String(found.clone()));
        }
        let (min, max) = self.lengths();
        for keyword in &self.keywords {
            if let Keyword::Pattern(pattern) = keyword {
                if let Some(found) =
                    pattern_samples(pattern, min, max).find(|sample| accepts(sample))
                {
                    return Some(Value::String(found));
                }
            }
        }
        if self
            .keywords
            .iter()
            .any(|keyword| matches!(keyword, Keyword::Pattern(_)))
        {
            return None;
        }
        let length = name.chars().count() as u64;
        let resized = if max.is_some_and(|max| length > max) {
            name.chars().take(usize::try_from(max?).ok()?).collect()
        } else if min.is_some_and(|min| length < min) {
            crate::ir::sample_string_of_length(min?)
        } else {
            return None;
        };
        accepts(&resized).then_some(Value::String(resized))
    }

    /// `count` pairwise-distinct values these item keywords accept: `kept`
    /// first (themselves distinct and accepted), then values built from the
    /// first of them, deterministically — the strings a `pattern` matches, an
    /// `enum`'s members, numbered variants of a string with neither within its
    /// lengths, or numbers stepped up within the bounds and onto any
    /// `multipleOf` grid. `None` where `kept` is empty, holds anything but
    /// strings or numbers, or not enough such values are found.
    #[must_use]
    pub fn distinct_items(&self, kept: &[Value], count: usize) -> Option<Vec<Value>> {
        let accepted = |value: &Value| self.verdict(value) == Verdict::Accepted;
        let mut out: Vec<Value> = Vec::new();
        for value in kept.iter().take(count) {
            if !accepted(value) || out.iter().any(|seen| json_equal(seen, value)) {
                return None;
            }
            out.push(value.clone());
        }
        let first = kept.first()?;
        let candidates: Box<dyn Iterator<Item = Value>> = match first {
            Value::String(text) => {
                let pattern = self.keywords.iter().find_map(|keyword| match keyword {
                    Keyword::Pattern(pattern) => Some(pattern.clone()),
                    _ => None,
                });
                let members: Vec<Value> = self
                    .keywords
                    .iter()
                    .flat_map(|keyword| match keyword {
                        Keyword::Enum(values) => values.clone(),
                        Keyword::Const(value) => vec![value.clone()],
                        _ => Vec::new(),
                    })
                    .collect();
                let (min, max) = self.lengths();
                if let Some(pattern) = pattern {
                    Box::new(pattern_samples(&pattern, min, max).map(Value::String))
                } else if !members.is_empty() {
                    Box::new(members.into_iter())
                } else if self
                    .keywords
                    .iter()
                    .any(|keyword| matches!(keyword, Keyword::Format(_)))
                {
                    return None;
                } else {
                    let text = text.clone();
                    Box::new((2..=count + 64).map(move |n| {
                        let suffix = n.to_string();
                        let room = max.map_or(usize::MAX, |max| {
                            usize::try_from(max)
                                .unwrap_or(usize::MAX)
                                .saturating_sub(suffix.len())
                        });
                        Value::String(format!(
                            "{}{suffix}",
                            text.chars().take(room).collect::<String>()
                        ))
                    }))
                }
            }
            Value::Number(number) => {
                let start = number.as_f64()?;
                let integer = number.is_i64() || number.is_u64();
                let step = match self.keywords.iter().find_map(|keyword| match keyword {
                    Keyword::MultipleOf(step) => Some(step.get()),
                    _ => None,
                }) {
                    Some(step) if integer => integer_multiple(step)?,
                    Some(step) => step,
                    None => 1.0,
                };
                Box::new((1..=count + 64).filter_map(move |n| {
                    #[allow(clippy::cast_precision_loss, reason = "a handful of steps")]
                    let value = start + step * n as f64;
                    if integer {
                        #[allow(
                            clippy::cast_possible_truncation,
                            reason = "integral by construction"
                        )]
                        Some(Value::from(value.round() as i64))
                    } else {
                        serde_json::Number::from_f64(value).map(Value::Number)
                    }
                }))
            }
            _ => return None,
        };
        for candidate in candidates {
            if out.len() >= count {
                break;
            }
            if same_kind(&candidate, first)
                && accepted(&candidate)
                && !out.iter().any(|seen| json_equal(seen, &candidate))
            {
                out.push(candidate);
            }
        }
        (out.len() == count).then_some(out)
    }

    /// The tightest declared `minLength` and `maxLength`.
    fn lengths(&self) -> (Option<u64>, Option<u64>) {
        let mut min: Option<u64> = None;
        let mut max: Option<u64> = None;
        for keyword in &self.keywords {
            match keyword {
                Keyword::MinLength(n) => min = Some(min.map_or(*n, |m| m.max(*n))),
                Keyword::MaxLength(n) => max = Some(max.map_or(*n, |m| m.min(*n))),
                _ => {}
            }
        }
        (min, max)
    }

    fn construct_number(&self, fern: &serde_json::Number) -> Option<Value> {
        let value = fern.as_f64()?;
        let integer_format = self
            .keywords
            .iter()
            .any(|keyword| matches!(keyword, Keyword::Format(Format::Int32 | Format::Int64)));
        let integer = fern.is_i64() || fern.is_u64() || (integer_format && value.fract() == 0.0);
        let mut low = f64::NEG_INFINITY;
        let mut high = f64::INFINITY;
        let mut steps = Vec::new();
        let step_up = if integer { 1.0 } else { 0.1 };
        for keyword in &self.keywords {
            match keyword {
                Keyword::Minimum(n) => low = low.max(n.get()),
                Keyword::ExclusiveMinimum(n) => low = low.max(n.get() + step_up),
                Keyword::Maximum(n) => high = high.min(n.get()),
                Keyword::ExclusiveMaximum(n) => high = high.min(n.get() - step_up),
                Keyword::MultipleOf(n) => steps.push(n.get()),
                Keyword::Format(Format::Int32) => {
                    low = low.max(f64::from(i32::MIN));
                    high = high.min(f64::from(i32::MAX));
                }
                // The nearest doubles inside the signed 64-bit range.
                Keyword::Format(Format::Int64) => {
                    low = low.max(-(2f64.powi(63)));
                    high = high.min(2f64.powi(63) - 1024.0);
                }
                _ => {}
            }
        }
        let declared = self.keywords.iter().flat_map(|keyword| match keyword {
            Keyword::Const(value) => vec![value.clone()],
            Keyword::Enum(values) => values.clone(),
            _ => Vec::new(),
        });
        for value in declared {
            let kind_matches = if integer {
                value.is_i64() || value.is_u64()
            } else {
                value.is_number()
            };
            if kind_matches && self.verdict(&value) == Verdict::Accepted {
                return Some(value);
            }
        }
        if integer {
            low = low.ceil();
            high = high.floor();
        }
        let mut candidate = value.clamp(low.min(high), high.max(low));
        if let Some(step) = steps.first().copied().filter(|step| *step > 0.0) {
            let unit = if integer {
                integer_multiple(step)?
            } else {
                step
            };
            candidate = (candidate / unit).ceil() * unit;
            if candidate > high {
                candidate = (high / unit).floor() * unit;
            }
        }
        let number = if integer {
            #[allow(
                clippy::cast_possible_truncation,
                reason = "the bounds were checked finite and integral"
            )]
            serde_json::Number::from(candidate.round() as i64)
        } else {
            serde_json::Number::from_f64((candidate * 1e9).round() / 1e9)?
        };
        Some(Value::Number(number))
    }

    fn construct_array(&self, items: &[Value]) -> Option<Value> {
        let mut min = 0u64;
        let mut max = u64::MAX;
        for keyword in &self.keywords {
            match keyword {
                Keyword::MinItems(n) => min = min.max(*n),
                Keyword::MaxItems(n) => max = max.min(*n),
                _ => {}
            }
        }
        let length = items.len() as u64;
        let target = usize::try_from(length.clamp(min, max.max(min))).ok()?;
        let first = items.first()?;
        let mut out: Vec<Value> = items.iter().take(target).cloned().collect();
        out.resize(target, first.clone());
        Some(Value::Array(out))
    }
}

/// The smallest integer multiple of `step` among its first thousand: an
/// integer instance of a fractional `multipleOf` is a multiple of its integer
/// multiples. `None` where none of those is an integer.
fn integer_multiple(step: f64) -> Option<f64> {
    let mut unit = step;
    for _ in 0..1000 {
        if (unit - unit.round()).abs() < 1e-9 {
            return Some(unit.round().max(1.0));
        }
        unit += step;
    }
    None
}

/// Whether two values are the same JSON kind, numbers of either form alike.
fn same_kind(left: &Value, right: &Value) -> bool {
    std::mem::discriminant(left) == std::mem::discriminant(right)
}

/// Where crozier's value came from.
#[derive(Debug, Clone, PartialEq)]
pub enum Choice {
    /// The specification's own declared example.
    Example(Value),
    /// The schema's declared `default`.
    Default(Value),
    /// A value built to satisfy every keyword.
    Constructed(Value),
}

impl Choice {
    /// The chosen value.
    #[must_use]
    pub fn value(&self) -> &Value {
        match self {
            Choice::Example(value) | Choice::Default(value) | Choice::Constructed(value) => value,
        }
    }
}

/// The values `schema`'s `not` excludes, where it is nothing but an `enum` or
/// a `const`, a string `type` and annotations: Harbour's `not: {enum: [ebb,
/// neap]}`. Empty for any other `not`, whose meaning is not read.
fn excluded_values(schema: &Schema) -> Vec<Value> {
    let Some(Value::Object(not)) = &schema.not_schema else {
        return Vec::new();
    };
    const READ: [&str; 8] = [
        "enum",
        "const",
        "type",
        "description",
        "title",
        "example",
        "examples",
        "default",
    ];
    if not.keys().any(|key| !READ.contains(&key.as_str())) {
        return Vec::new();
    }
    let mut out: Vec<Value> = not
        .get("enum")
        .and_then(Value::as_array)
        .cloned()
        .unwrap_or_default();
    out.extend(not.get("const").cloned());
    // A `not` beside a type other than the members' excludes nothing of theirs.
    match not.get("type") {
        None => out,
        Some(Value::String(ty)) => out
            .into_iter()
            .filter(|value| json_type_admits(ty, value))
            .collect(),
        Some(_) => Vec::new(),
    }
}

/// Whether the JSON Schema `type` name `ty` admits `value`.
fn json_type_admits(ty: &str, value: &Value) -> bool {
    match (ty, value) {
        ("string", Value::String(_))
        | ("number", Value::Number(_))
        | ("boolean", Value::Bool(_))
        | ("null", Value::Null)
        | ("array", Value::Array(_))
        | ("object", Value::Object(_)) => true,
        ("integer", Value::Number(n)) => {
            n.is_i64() || n.is_u64() || n.as_f64().is_some_and(|n| n.fract() == 0.0)
        }
        _ => false,
    }
}

/// How deep [`seed_of`] builds nested lists before giving up.
const SEED_DEPTH: usize = 8;

/// The value `schema`'s own shape builds, for a list Fern writes with no
/// item: a `const`, else the first `enum` member it accepts, else `null`
/// where it admits null (`nullable`, a `null` type, or a `null` member of its
/// `oneOf` or `anyOf`), else by its first other type — a string `"string"`, a
/// number `1.1`, an integer `1`, a boolean `true` (each replaced by the
/// schema's repair where its keywords reject it), a list each of its
/// `prefixItems`' values or `minItems` (at least one) copies of its items',
/// and an object its required properties' values. A `oneOf` or `anyOf`
/// builds its first member that builds one, its inline members before its
/// references; a free-form schema (`{}`) is Fern's own free-form value,
/// `{"key": "value"}`. Every value is one the schema's in-scope keywords
/// accept; `None` where it has no such shape — an object composed by
/// `allOf`, a `$ref` that does not resolve or is already being built.
#[must_use]
pub fn seed_of(schema: &Schema, schemas: &IndexMap<String, Schema>, depth: usize) -> Option<Value> {
    seed_in(schema, schemas, depth, &mut Vec::new())
}

fn seed_in(
    schema: &Schema,
    schemas: &IndexMap<String, Schema>,
    depth: usize,
    visiting: &mut Vec<String>,
) -> Option<Value> {
    if depth > SEED_DEPTH {
        return None;
    }
    if let Some(reference) = &schema.reference {
        let key = reference.strip_prefix("#/components/schemas/")?;
        if visiting.iter().any(|seen| seen == key) {
            return None;
        }
        let target = schemas.get(key)?;
        visiting.push(key.to_owned());
        let seed = seed_in(target, schemas, depth + 1, visiting);
        visiting.pop();
        return seed;
    }
    let mut constraints = ValueConstraints::default();
    constraints.collect(schema, schemas, depth + 1);
    let accepted = |value: &Value| {
        constraints.verdict(value) == Verdict::Accepted
            && !constraints
                .excluded
                .iter()
                .any(|excluded| json_equal(excluded, value))
    };
    if let Some(value) = &schema.const_value {
        return accepted(value).then(|| value.clone());
    }
    if let Some(values) = &schema.enum_values {
        return values.iter().find(|value| accepted(value)).cloned();
    }
    let types: Vec<&str> = match &schema.ty {
        Some(crate::openapi::TypeField::Single(ty)) => vec![ty.as_str()],
        Some(crate::openapi::TypeField::Multiple(types)) => {
            types.iter().map(String::as_str).collect()
        }
        None => Vec::new(),
    };
    let members: Vec<&Schema> = schema
        .one_of
        .iter()
        .chain(&schema.any_of)
        .flatten()
        .collect();
    let null_member = members.iter().any(
        |member| matches!(&member.ty, Some(crate::openapi::TypeField::Single(ty)) if ty == "null"),
    );
    if schema.nullable == Some(true) || types.contains(&"null") || null_member {
        return Some(Value::Null);
    }
    if !members.is_empty() {
        let (inline, references): (Vec<&Schema>, Vec<&Schema>) = members
            .into_iter()
            .partition(|member| member.reference.is_none());
        return inline
            .into_iter()
            .chain(references)
            .find_map(|member| seed_in(member, schemas, depth + 1, visiting))
            .filter(|value| accepted(value));
    }
    let prefix = schema
        .unmodeled_keywords
        .get("prefixItems")
        .and_then(Value::as_array);
    let composed = schema.all_of.is_some() || schema.discarded_all_of.is_some();
    let ty = match types.iter().copied().find(|ty| *ty != "null") {
        Some(ty) => ty,
        None if prefix.is_some() => "array",
        None if !schema.properties.is_empty() => "object",
        None if !composed && schema.items.is_none() && schema.additional_properties.is_none() => {
            return Some(serde_json::json!({"key": "value"})).filter(|value| accepted(value));
        }
        None => return None,
    };
    let repaired = |value: Value| {
        if accepted(&value) {
            Some(value)
        } else {
            constraints
                .choose(&value)
                .map(|choice| choice.value().clone())
                .filter(|value| accepted(value))
        }
    };
    match ty {
        "string" => repaired(Value::from("string")),
        "number" => repaired(Value::from(1.1)),
        "integer" => repaired(Value::from(1)),
        "boolean" => Some(Value::Bool(true)).filter(|value| accepted(value)),
        "array" => {
            let items: Vec<Value> = match prefix {
                Some(members) if !members.is_empty() => members
                    .iter()
                    .map(|member| {
                        let member: Schema = serde_json::from_value(member.clone()).ok()?;
                        seed_in(&member, schemas, depth + 1, visiting)
                    })
                    .collect::<Option<_>>()?,
                _ => {
                    let item = seed_in(schema.items.as_deref()?, schemas, depth + 1, visiting)?;
                    let count = constraints
                        .keywords
                        .iter()
                        .filter_map(|keyword| match keyword {
                            Keyword::MinItems(n) => usize::try_from(*n).ok(),
                            _ => None,
                        })
                        .max()
                        .unwrap_or(1)
                        .max(1);
                    vec![item; count]
                }
            };
            Some(Value::Array(items)).filter(|value| accepted(value))
        }
        "object" if !composed => {
            let mut object = serde_json::Map::new();
            for name in &schema.required {
                let property = schema.properties.get(name)?;
                object.insert(
                    name.clone(),
                    seed_in(property, schemas, depth + 1, visiting)?,
                );
            }
            Some(Value::Object(object)).filter(|value| accepted(value))
        }
        _ => None,
    }
}

/// The in-scope keywords `schema` itself declares, in a fixed order.
fn own_keywords(schema: &Schema) -> Vec<Keyword> {
    let unmodeled = &schema.unmodeled_keywords;
    let number = |key: &str| unmodeled.get(key).and_then(Value::as_f64);
    let count = |key: &str| unmodeled.get(key).and_then(Value::as_u64);
    let mut keywords = Vec::new();
    if let Some(values) = &schema.enum_values {
        keywords.push(Keyword::Enum(values.clone()));
    }
    if let Some(value) = &schema.const_value {
        keywords.push(Keyword::Const(value.clone()));
    }
    if let Some(pattern) = &schema.pattern {
        keywords.push(Keyword::Pattern(pattern.clone()));
    }
    if let Some(n) = schema.min_length {
        keywords.push(Keyword::MinLength(n));
    }
    if let Some(n) = schema.max_length {
        keywords.push(Keyword::MaxLength(n));
    }
    if let Some(format) = schema.format.as_deref().and_then(Format::parse) {
        keywords.push(Keyword::Format(format));
    }
    // OpenAPI 3.0 spells an exclusive bound as `exclusiveMinimum: true` beside
    // `minimum`; 3.1 as the number itself.
    let exclusive = |key: &str| unmodeled.get(key).and_then(Value::as_bool) == Some(true);
    if let Some(n) = schema
        .minimum
        .as_ref()
        .and_then(Value::as_f64)
        .and_then(Bound::new)
    {
        keywords.push(if exclusive("exclusiveMinimum") {
            Keyword::ExclusiveMinimum(n)
        } else {
            Keyword::Minimum(n)
        });
    }
    if let Some(n) = number("maximum").and_then(Bound::new) {
        keywords.push(if exclusive("exclusiveMaximum") {
            Keyword::ExclusiveMaximum(n)
        } else {
            Keyword::Maximum(n)
        });
    }
    if let Some(n) = number("exclusiveMinimum").and_then(Bound::new) {
        keywords.push(Keyword::ExclusiveMinimum(n));
    }
    if let Some(n) = number("exclusiveMaximum").and_then(Bound::new) {
        keywords.push(Keyword::ExclusiveMaximum(n));
    }
    if let Some(n) = number("multipleOf").and_then(Step::new) {
        keywords.push(Keyword::MultipleOf(n));
    }
    if let Some(n) = count("minItems") {
        keywords.push(Keyword::MinItems(n));
    }
    if let Some(n) = count("maxItems") {
        keywords.push(Keyword::MaxItems(n));
    }
    keywords
}

/// A value of each string format that format accepts: the sample a constructed
/// value starts from.
fn format_sample(format: Format) -> Option<&'static str> {
    Some(match format {
        Format::Date => "2023-01-15",
        Format::DateTime => "2024-01-15T09:30:00Z",
        Format::Time => "09:30:00Z",
        Format::Uuid => "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32",
        Format::Email => "user@example.com",
        Format::Uri => "https://example.com",
        Format::Ipv4 => "192.0.2.1",
        Format::Ipv6 => "2001:db8::1",
        Format::Hostname => "example.com",
        Format::Url => "https://example.com",
        Format::Byte => "c3RyaW5n",
        Format::Duration => "P1D",
        Format::Int32 | Format::Int64 => return None,
    })
}

/// Whether `text` is valid as a string of `format`; an integer format admits
/// every string.
#[must_use]
pub fn format_admits(format: Format, text: &str) -> bool {
    match format {
        Format::Date => full_date(text),
        Format::DateTime => text
            .split_once(['T', 't'])
            .is_some_and(|(date, time)| full_date(date) && full_time(time)),
        Format::Time => full_time(text),
        Format::Uuid => uuid(text),
        Format::Email => email(text),
        Format::Uri => uri(text),
        Format::Ipv4 => ipv4(text),
        Format::Ipv6 => text.parse::<std::net::Ipv6Addr>().is_ok(),
        Format::Hostname => hostname(text),
        Format::Url => url(text),
        Format::Byte => base64(text),
        Format::Duration => duration(text),
        Format::Int32 | Format::Int64 => true,
    }
}

fn digits(text: &str, count: usize) -> Option<u32> {
    (text.len() == count && text.bytes().all(|byte| byte.is_ascii_digit()))
        .then(|| text.parse().ok())
        .flatten()
}

/// RFC 3339 `full-date`.
pub(crate) fn full_date(text: &str) -> bool {
    let mut parts = text.split('-');
    let (Some(year), Some(month), Some(day), None) =
        (parts.next(), parts.next(), parts.next(), parts.next())
    else {
        return false;
    };
    let (Some(year), Some(month), Some(day)) = (digits(year, 4), digits(month, 2), digits(day, 2))
    else {
        return false;
    };
    let leap = year % 4 == 0 && (year % 100 != 0 || year % 400 == 0);
    let days = match month {
        1 | 3 | 5 | 7 | 8 | 10 | 12 => 31,
        4 | 6 | 9 | 11 => 30,
        2 if leap => 29,
        2 => 28,
        _ => return false,
    };
    (1..=days).contains(&day)
}

/// RFC 3339 `full-time`: `partial-time` and a `Z` or numeric offset.
fn full_time(text: &str) -> bool {
    let (time, offset) = if let Some(time) = text.strip_suffix(['Z', 'z']) {
        (time, None)
    } else {
        match text.rfind(['+', '-']) {
            Some(at) => (&text[..at], Some(&text[at + 1..])),
            None => return false,
        }
    };
    if let Some(offset) = offset {
        let Some((hours, minutes)) = offset.split_once(':') else {
            return false;
        };
        if digits(hours, 2).is_none_or(|h| h >= 24) || digits(minutes, 2).is_none_or(|m| m >= 60) {
            return false;
        }
    }
    let (whole, fraction) = time
        .split_once('.')
        .map_or((time, None), |(w, f)| (w, Some(f)));
    if fraction.is_some_and(|f| f.is_empty() || !f.bytes().all(|byte| byte.is_ascii_digit())) {
        return false;
    }
    let mut parts = whole.split(':');
    let (Some(hour), Some(minute), Some(second), None) =
        (parts.next(), parts.next(), parts.next(), parts.next())
    else {
        return false;
    };
    digits(hour, 2).is_some_and(|h| h < 24)
        && digits(minute, 2).is_some_and(|m| m < 60)
        && digits(second, 2).is_some_and(|s| s <= 60)
}

fn uuid(text: &str) -> bool {
    let groups: Vec<&str> = text.split('-').collect();
    groups.len() == 5
        && groups.iter().zip([8, 4, 4, 4, 12]).all(|(group, length)| {
            group.len() == length && group.bytes().all(|b| b.is_ascii_hexdigit())
        })
}

fn email(text: &str) -> bool {
    let Some((local, domain)) = text.rsplit_once('@') else {
        return false;
    };
    const SPECIALS: &str = "!#$%&'*+/=?^_`{|}~.-";
    !local.is_empty()
        && !local.starts_with('.')
        && !local.ends_with('.')
        && !local.contains("..")
        && local
            .chars()
            .all(|c| c.is_ascii_alphanumeric() || SPECIALS.contains(c))
        && (hostname(domain)
            || domain
                .strip_prefix('[')
                .and_then(|rest| rest.strip_suffix(']'))
                .is_some_and(|address| {
                    ipv4(address)
                        || address
                            .strip_prefix("IPv6:")
                            .is_some_and(|v6| v6.parse::<std::net::Ipv6Addr>().is_ok())
                }))
}

/// An RFC 3986 URI: a scheme, a colon, and only characters a URI may hold.
fn uri(text: &str) -> bool {
    let Some((scheme, rest)) = text.split_once(':') else {
        return false;
    };
    let mut scheme_chars = scheme.chars();
    scheme_chars.next().is_some_and(|c| c.is_ascii_alphabetic())
        && scheme_chars.all(|c| c.is_ascii_alphanumeric() || "+-.".contains(c))
        && rest
            .chars()
            .all(|c| c.is_ascii_alphanumeric() || "-._~:/?#[]@!$&'()*+,;=%".contains(c))
        && rest.match_indices('%').all(|(at, _)| {
            rest.get(at + 1..at + 3)
                .is_some_and(|hex| hex.bytes().all(|b| b.is_ascii_hexdigit()))
        })
}

/// An absolute URL as a request validator reads `format: url`: an `http`,
/// `https` or `ftp` scheme, `://`, and a non-empty authority, with no
/// whitespace anywhere.
fn url(text: &str) -> bool {
    let lower = text.to_ascii_lowercase();
    let Some(rest) = ["http://", "https://", "ftp://"]
        .iter()
        .find_map(|scheme| lower.strip_prefix(scheme))
    else {
        return false;
    };
    let authority = rest.split(['/', '?', '#']).next().unwrap_or_default();
    let host = authority.rsplit('@').next().unwrap_or_default();
    let host = host.split(':').next().unwrap_or_default();
    !host.is_empty() && !text.chars().any(char::is_whitespace)
}

/// RFC 4648 base64: groups of four alphabet characters, the last one or two
/// of the final group `=` padding.
fn base64(text: &str) -> bool {
    let bytes = text.as_bytes();
    if !bytes.len().is_multiple_of(4) {
        return false;
    }
    let padding = bytes.iter().rev().take_while(|b| **b == b'=').count();
    padding <= 2
        && bytes[..bytes.len() - padding]
            .iter()
            .all(|b| b.is_ascii_alphanumeric() || *b == b'+' || *b == b'/')
}

/// An ISO 8601 duration: `P`, then years, months and days and a `T` with
/// hours, minutes and seconds, each optional but at least one present, or
/// weeks alone.
fn duration(text: &str) -> bool {
    let Some(rest) = text.strip_prefix('P') else {
        return false;
    };
    if let Some(weeks) = rest.strip_suffix('W') {
        return !weeks.is_empty() && weeks.bytes().all(|b| b.is_ascii_digit());
    }
    let (date, time) = match rest.split_once('T') {
        Some((date, time)) => (date, Some(time)),
        None => (rest, None),
    };
    // Each part's designators in order, each after at least one digit.
    let units = |part: &str, order: &[u8]| -> Option<usize> {
        let mut next = 0;
        let mut count = 0;
        let mut digits = 0;
        for b in part.bytes() {
            if b.is_ascii_digit() {
                digits += 1;
                continue;
            }
            let at = order[next..].iter().position(|unit| *unit == b)? + next;
            if digits == 0 {
                return None;
            }
            next = at + 1;
            digits = 0;
            count += 1;
        }
        (digits == 0).then_some(count)
    };
    let Some(date_units) = units(date, b"YMD") else {
        return false;
    };
    match time {
        None => date_units > 0,
        Some(time) => units(time, b"HMS").is_some_and(|n| n > 0),
    }
}

fn ipv4(text: &str) -> bool {
    let octets: Vec<&str> = text.split('.').collect();
    octets.len() == 4
        && octets.iter().all(|octet| {
            !octet.is_empty()
                && octet.len() <= 3
                && octet.bytes().all(|b| b.is_ascii_digit())
                && (octet.len() == 1 || !octet.starts_with('0'))
                && octet.parse::<u16>().is_ok_and(|n| n <= 255)
        })
}

/// An RFC 1123 host name: dot-separated labels of letters, digits and inner
/// hyphens, each at most 63 long, at most 253 in all.
fn hostname(text: &str) -> bool {
    let text = text.strip_suffix('.').unwrap_or(text);
    !text.is_empty()
        && text.len() <= 253
        && text.split('.').all(|label| {
            !label.is_empty()
                && label.len() <= 63
                && !label.starts_with('-')
                && !label.ends_with('-')
                && label
                    .bytes()
                    .all(|b| b.is_ascii_alphanumeric() || b == b'-')
        })
}

/// Strings `pattern` matches, shortest first, deterministically: each
/// repetition is stretched by the same number of extra rounds, from none up,
/// under each choice of alternative (first, then last). Empty when crozier
/// cannot read the pattern (a lookaround, a backreference).
fn pattern_samples(
    pattern: &str,
    min: Option<u64>,
    max: Option<u64>,
) -> impl Iterator<Item = String> {
    let hir = regex_syntax::ParserBuilder::new()
        .build()
        .parse(pattern)
        .ok();
    let limit = usize::try_from(
        min.unwrap_or(0)
            .max(16)
            .min(max.unwrap_or(u64::MAX))
            .min(256),
    )
    .unwrap_or(16);
    [false, true].into_iter().flat_map(move |last| {
        let hir = hir.clone();
        (0..=limit).filter_map(move |extra| {
            let mut out = String::new();
            sample(hir.as_ref()?, extra, last, &mut out).then_some(out)
        })
    })
}

/// Append one string `hir` matches to `out`; `false` when it holds a class
/// with no character to pick.
fn sample(hir: &regex_syntax::hir::Hir, extra: usize, last: bool, out: &mut String) -> bool {
    use regex_syntax::hir::{Class, HirKind};
    match hir.kind() {
        HirKind::Empty | HirKind::Look(_) => true,
        HirKind::Literal(literal) => match std::str::from_utf8(&literal.0) {
            Ok(text) => {
                out.push_str(text);
                true
            }
            Err(_) => false,
        },
        HirKind::Class(Class::Unicode(class)) => {
            let ranges: Vec<(char, char)> = class
                .ranges()
                .iter()
                .map(|r| (r.start(), r.end()))
                .collect();
            match pick(&ranges) {
                Some(c) => {
                    out.push(c);
                    true
                }
                None => false,
            }
        }
        HirKind::Class(Class::Bytes(class)) => {
            let ranges: Vec<(char, char)> = class
                .ranges()
                .iter()
                .filter(|r| r.start() < 0x80)
                .map(|r| (char::from(r.start()), char::from(r.end().min(0x7f))))
                .collect();
            match pick(&ranges) {
                Some(c) => {
                    out.push(c);
                    true
                }
                None => false,
            }
        }
        HirKind::Repetition(repetition) => {
            let wanted = u64::from(repetition.min).saturating_add(extra as u64);
            let count = repetition
                .max
                .map_or(wanted, |max| wanted.min(u64::from(max)));
            (0..count).all(|_| sample(&repetition.sub, extra, last, out))
        }
        HirKind::Capture(capture) => sample(&capture.sub, extra, last, out),
        HirKind::Concat(parts) => parts.iter().all(|part| sample(part, extra, last, out)),
        HirKind::Alternation(branches) => {
            let branch = if last {
                branches.last()
            } else {
                branches.first()
            };
            branch.is_some_and(|branch| sample(branch, extra, last, out))
        }
    }
}

/// The character a constructed string takes from a class: a letter or digit
/// people read as a placeholder where the class holds one, else a space where
/// it holds one (`\s`), else its first printable ASCII character, else its
/// first character.
fn pick(ranges: &[(char, char)]) -> Option<char> {
    let holds = |c: char| {
        ranges
            .iter()
            .any(|(start, end)| (*start..=*end).contains(&c))
    };
    ['a', 'A', '0', '1', 'x', '_', '-', '.', ' ']
        .into_iter()
        .find(|c| holds(*c))
        .or_else(|| (' '..='~').find(|c| holds(*c)))
        .or_else(|| ranges.first().map(|(start, _)| *start))
}

/// A worked-example scalar as Python source spells it, read as the JSON value
/// it stands for: a string literal, a number, `True` or `False`. `None` for
/// anything else (a list, a constructor call, a member access, a bytes
/// literal, `None` itself).
#[must_use]
pub fn python_value(literal: &str) -> Option<Value> {
    let literal = literal.trim();
    match literal {
        "True" => return Some(Value::Bool(true)),
        "False" => return Some(Value::Bool(false)),
        _ => {}
    }
    for quote in ['"', '\''] {
        if let Some(body) = literal
            .strip_prefix(quote)
            .and_then(|rest| rest.strip_suffix(quote))
        {
            return python_string_body(body).map(Value::String);
        }
    }
    if literal.starts_with(|c: char| c.is_ascii_digit() || c == '-') {
        return serde_json::from_str::<serde_json::Number>(literal)
            .ok()
            .map(Value::Number);
    }
    None
}

/// Fern's construction of a worked-example value a schema can reject, named
/// by the catalog id of the departure that corrects it.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub enum Mechanism {
    /// A string written as the name of the parameter or property it fills.
    Name,
    /// A string written as Fern's fixed `"string"` or `"value"` placeholder.
    Placeholder,
    /// A string Fern's IR fallback sizes by the declared lengths alone.
    Sized,
    /// A number written as Fern's fixed `1`, `1000000` or `1.1`.
    Number,
    /// A list written with Fern's fixed number of items.
    Array,
    /// A string enum's first member, which the earlier
    /// `pattern-narrowed-enum-example` departure corrects.
    EnumMember,
    /// A declared integer past 2^53 written as the double nearest it, which
    /// the earlier `int64-example-rounded-out-of-range` departure corrects.
    Rounded,
    /// A value the specification itself declares — an `example`, `examples`
    /// or `default` at any level, an enclosing body's example included — that
    /// the schema it documents rejects.
    Declared,
}

impl Mechanism {
    /// Every mechanism an inventory row may name.
    pub const ALL: [Mechanism; 8] = [
        Mechanism::Name,
        Mechanism::Placeholder,
        Mechanism::Sized,
        Mechanism::Number,
        Mechanism::Array,
        Mechanism::EnumMember,
        Mechanism::Rounded,
        Mechanism::Declared,
    ];

    /// The mechanisms the `schema-rejected-*` departures repair.
    pub const REPAIRED: [Mechanism; 6] = [
        Mechanism::Name,
        Mechanism::Placeholder,
        Mechanism::Sized,
        Mechanism::Number,
        Mechanism::Array,
        Mechanism::Declared,
    ];

    /// The repaired mechanisms that write one scalar.
    pub const SCALAR: [Mechanism; 5] = [
        Mechanism::Name,
        Mechanism::Placeholder,
        Mechanism::Sized,
        Mechanism::Number,
        Mechanism::Declared,
    ];

    /// The catalog id of the departure that corrects this construction.
    #[must_use]
    pub fn id(self) -> &'static str {
        match self {
            Mechanism::Name => "schema-rejected-name-example",
            Mechanism::Placeholder => "schema-rejected-placeholder-string-example",
            Mechanism::Sized => "schema-rejected-sized-string-example",
            Mechanism::Number => "schema-rejected-number-example",
            Mechanism::Array => "schema-rejected-array-length-example",
            Mechanism::EnumMember => "pattern-narrowed-enum-example",
            Mechanism::Rounded => "int64-example-rounded-out-of-range",
            Mechanism::Declared => "schema-rejected-declared-example",
        }
    }

    /// The mechanism whose departure is the catalog id `id`, if one is.
    #[must_use]
    pub fn parse(id: &str) -> Option<Self> {
        Self::ALL.into_iter().find(|mechanism| mechanism.id() == id)
    }
}

/// Why an inventoried value is, or is not, written differently from Fern.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
pub enum Disposition {
    /// crozier writes a value the schema accepts instead.
    Repaired,
    /// The value is the specification's own declared example, which stays.
    DeclaredInSpec,
    /// Only a keyword or format outside the set in scope rejects the value.
    OutOfScopeKeyword,
    /// crozier cannot decide whether a replacement is valid.
    ResidualUndecidable,
    /// No value satisfies every keyword, or crozier cannot build one.
    ResidualUnconstructible,
    /// The schema provably accepts no value of the type it is generated as
    /// ([`ValueConstraints::admits_nothing`]): the specification contradicts
    /// itself, so no value crozier could write is valid, and Fern's stays.
    UnsatisfiableSchema,
}

impl Disposition {
    /// Every disposition, in the inventory's vocabulary order.
    pub const ALL: [Disposition; 6] = [
        Disposition::Repaired,
        Disposition::DeclaredInSpec,
        Disposition::OutOfScopeKeyword,
        Disposition::ResidualUndecidable,
        Disposition::ResidualUnconstructible,
        Disposition::UnsatisfiableSchema,
    ];

    /// The disposition as the inventory spells it.
    #[must_use]
    pub fn as_str(self) -> &'static str {
        match self {
            Disposition::Repaired => "repaired",
            Disposition::DeclaredInSpec => "declared-in-spec",
            Disposition::OutOfScopeKeyword => "out-of-scope-keyword",
            Disposition::ResidualUndecidable => "residual-undecidable",
            Disposition::ResidualUnconstructible => "residual-unconstructible",
            Disposition::UnsatisfiableSchema => "unsatisfiable-schema",
        }
    }

    /// The disposition spelled `text`.
    #[must_use]
    pub fn parse(text: &str) -> Option<Self> {
        Self::ALL.into_iter().find(|d| d.as_str() == text)
    }
}

/// One worked-example value a schema rejects, wherever it stands.
#[derive(Debug, Clone, PartialEq)]
pub struct Finding {
    /// The keyword argument and, inside a body, the dotted path to the value.
    pub argument: String,
    /// The value as Fern's construction writes it.
    pub fern: String,
    /// The value as crozier writes it: `fern` unless repaired.
    pub crozier: String,
    /// The rejecting keyword and its declared value.
    pub constraint: Keyword,
    /// The construction the value is, where it is Fern's own.
    pub mechanism: Option<Mechanism>,
    /// What crozier does about it.
    pub disposition: Disposition,
}

/// A [`Finding`] at the line crozier wrote it.
#[derive(Debug, Clone, PartialEq)]
pub struct ExampleValue {
    /// The generated file's `/`-separated path relative to the SDK root.
    pub file: String,
    /// crozier's 1-based line in that file.
    pub line: std::num::NonZeroUsize,
    /// The value, its constraint and what crozier does about it.
    pub finding: Finding,
}

/// The record a recording `crozier generate` writes: the environment variable
/// naming the directory, under [`record_file_name`] of the output directory.
pub const RECORD_ENV: &str = "CROZIER_RECORD_EXAMPLE_VALUES";

/// The file, inside [`RECORD_ENV`]'s directory, holding the values generated
/// into `output`: a digest of its canonical path, so a test that knows only
/// the directory it generated into finds the record.
#[must_use]
pub fn record_file_name(output: &std::path::Path) -> String {
    let canonical = output
        .canonicalize()
        .unwrap_or_else(|_| output.to_path_buf());
    let mut hash: u64 = 0xcbf2_9ce4_8422_2325;
    for byte in canonical.to_string_lossy().bytes() {
        hash ^= u64::from(byte);
        hash = hash.wrapping_mul(0x0100_0000_01b3);
    }
    format!("{hash:016x}.tsv")
}

/// A field as a record writes it: tabs, newlines and backslashes escaped.
fn escape(text: &str) -> String {
    text.replace('\\', "\\\\")
        .replace('\t', "\\t")
        .replace('\n', "\\n")
}

/// A field a record wrote, unescaped; `None` for a backslash [`escape`]
/// never writes.
fn unescape(text: &str) -> Option<String> {
    let mut out = String::new();
    let mut chars = text.chars();
    while let Some(c) = chars.next() {
        if c == '\\' {
            out.push(match chars.next()? {
                't' => '\t',
                'n' => '\n',
                '\\' => '\\',
                _ => return None,
            });
        } else {
            out.push(c);
        }
    }
    Some(out)
}

impl ExampleValue {
    /// The value as one tab-separated record line.
    #[must_use]
    pub fn render(&self) -> String {
        let finding = &self.finding;
        [
            escape(&self.file),
            self.line.to_string(),
            escape(&finding.argument),
            escape(&finding.fern),
            escape(&finding.crozier),
            escape(&finding.constraint.to_string()),
            finding.mechanism.map_or("-", Mechanism::id).to_string(),
            finding.disposition.as_str().to_string(),
        ]
        .join("\t")
    }

    /// The value a record line holds; `None` for a line that is not one, a
    /// line number of zero, an escape the record never writes or a
    /// constraint no keyword spells included.
    #[must_use]
    pub fn parse(line: &str) -> Option<Self> {
        let fields: Vec<&str> = line.split('\t').collect();
        let [file, number, argument, fern, crozier, constraint, mechanism, disposition] =
            fields.as_slice()
        else {
            return None;
        };
        Some(Self {
            file: unescape(file)?,
            line: number.parse().ok()?,
            finding: Finding {
                argument: unescape(argument)?,
                fern: unescape(fern)?,
                crozier: unescape(crozier)?,
                constraint: Keyword::parse(&unescape(constraint)?)?,
                mechanism: match *mechanism {
                    "-" => None,
                    id => Some(Mechanism::parse(id)?),
                },
                disposition: Disposition::parse(disposition)?,
            },
        })
    }
}

/// The text a Python string literal's body (between its quotes) spells:
/// the escapes crozier's writers emit decoded, any other backslash refused.
fn python_string_body(body: &str) -> Option<String> {
    let mut out = String::new();
    let mut chars = body.chars();
    while let Some(c) = chars.next() {
        if c != '\\' {
            out.push(c);
            continue;
        }
        match chars.next()? {
            '\\' => out.push('\\'),
            '\'' => out.push('\''),
            '"' => out.push('"'),
            'n' => out.push('\n'),
            'r' => out.push('\r'),
            't' => out.push('\t'),
            'u' => {
                let hex: String = chars.by_ref().take(4).collect();
                out.push(char::from_u32(u32::from_str_radix(&hex, 16).ok()?)?);
            }
            'x' => {
                let hex: String = chars.by_ref().take(2).collect();
                out.push(char::from_u32(u32::from_str_radix(&hex, 16).ok()?)?);
            }
            _ => return None,
        }
    }
    Some(out)
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    fn constraints(schema: serde_json::Value) -> Box<ValueConstraints> {
        let doc: OpenApi = serde_json::from_value(serde_json::json!({
            "openapi": "3.1.0",
            "info": {"title": "t", "version": "1"},
            "paths": {},
            "components": {"schemas": {"Snowflake": {
                "type": "string", "pattern": "^(0|[1-9][0-9]*)$", "format": "snowflake"
            }}}
        }))
        .unwrap();
        let schema: Schema = serde_json::from_value(schema).unwrap();
        ValueConstraints::of(&schema, &doc.components.schemas).expect("constrained")
    }

    fn object_rejection_of(schema: serde_json::Value) -> Option<String> {
        let schema: Schema = serde_json::from_value(schema).unwrap();
        ValueConstraints::of(&schema, &IndexMap::new())
            .and_then(|c| c.object_rejection())
            .map(|keyword| keyword.to_string())
    }

    #[test]
    fn an_object_schema_no_object_satisfies_is_proved_and_one_some_object_does_is_not() {
        // AssemblyAI: a closed part declaring only `audio_url`, beside a
        // closed part declaring `speech_models` but not `audio_url`.
        let closed = |extra: serde_json::Value| {
            json!({"allOf": [
                {"type": "object", "additionalProperties": false,
                 "required": ["audio_url"], "properties": {"audio_url": {"type": "string"}}},
                {"type": "object", "additionalProperties": false, "required": ["speech_models"],
                 "properties": extra},
            ]})
        };
        assert_eq!(
            object_rejection_of(closed(json!({"speech_models": {"type": "array"}}))).as_deref(),
            Some("allOf=2")
        );
        // Each closed part declaring every required name lifts the conflict.
        assert_eq!(
            object_rejection_of(json!({"allOf": [
                {"type": "object", "additionalProperties": false, "required": ["audio_url"],
                 "properties": {"audio_url": {"type": "string"}, "speech_models": {"type": "array"}}},
                {"type": "object", "additionalProperties": false, "required": ["speech_models"],
                 "properties": {"audio_url": {"type": "string"}, "speech_models": {"type": "array"}}},
            ]})),
            None
        );
        // A required name no part declares is no conflict between parts
        // (pai-os's `thread_id`), and neither is a closed part declaring
        // nothing of its own (Benchling's `OligoCreate`).
        assert_eq!(
            object_rejection_of(json!({"type": "object", "additionalProperties": false,
                "required": ["thread_id"], "properties": {"assistant_id": {"type": "string"}}})),
            None
        );
        assert_eq!(
            object_rejection_of(json!({"additionalProperties": false, "allOf": [
                {"type": "object", "required": ["name"], "properties": {"name": {"type": "string"}}}
            ]})),
            None
        );
        // Palo Alto's `lifetime`: four open objects requiring nothing.
        let unit =
            |name: &str| json!({"type": "object", "properties": {name: {"type": "integer"}}});
        assert_eq!(
            object_rejection_of(json!({"oneOf": [
                unit("seconds"), unit("minutes"), unit("hours"), unit("days")
            ]}))
            .as_deref(),
            Some("oneOf=4")
        );
        // A member requiring a name another lacks is matched alone by its
        // natural object; so is one whose shared name is typed apart, or
        // tagged apart, and a discriminated union is never read.
        assert_eq!(
            object_rejection_of(json!({"oneOf": [
                unit("seconds"),
                {"type": "object", "required": ["minutes"], "properties": {"minutes": {"type": "integer"}}},
            ]})),
            None
        );
        assert_eq!(
            object_rejection_of(json!({"oneOf": [
                {"type": "object", "required": ["assets"], "properties": {"assets": {"type": "array"}}},
                {"type": "object", "required": ["assets"], "properties": {"assets": {"type": "integer"}}},
            ]})),
            None
        );
        let tagged = |kind: &str| json!({"type": "object", "properties": {"type": {"type": "string", "enum": [kind]}}});
        assert_eq!(
            object_rejection_of(json!({"oneOf": [tagged("basic"), tagged("ldap")]})),
            None
        );
        assert_eq!(
            object_rejection_of(json!({
                "oneOf": [unit("seconds"), unit("minutes")],
                "discriminator": {"propertyName": "kind"}
            })),
            None
        );
    }

    #[test]
    fn an_object_value_s_keys_are_read_from_its_construction() {
        assert_eq!(
            object_keys(r#"LifetimeSeconds(seconds=180, unit=Unit.S)"#),
            Some(vec!["seconds".to_owned(), "unit".to_owned()])
        );
        assert_eq!(
            object_keys(r#"{"key": "value", "b": [1, 2]}"#),
            Some(vec!["key".to_owned(), "b".to_owned()])
        );
        assert_eq!(object_keys("LifetimeSeconds()"), Some(Vec::new()));
        assert_eq!(object_keys("\"seconds\""), None);
        assert_eq!(object_keys("180"), None);
    }

    fn rejected_by(c: &ValueConstraints, value: Value) -> String {
        match c.verdict(&value) {
            Verdict::Rejected(keyword) => keyword.to_string(),
            other => panic!("{value} was not rejected: {other:?}"),
        }
    }

    #[test]
    fn a_name_placeholder_is_rejected_by_the_referenced_pattern_and_repaired() {
        let c = constraints(serde_json::json!({"$ref": "#/components/schemas/Snowflake"}));
        assert_eq!(
            rejected_by(&c, Value::from("guild_id")),
            "pattern=^(0|[1-9][0-9]*)$"
        );
        // The unknown `snowflake` format is an annotation, not a rejection.
        assert_eq!(c.verdict(&Value::from("0")), Verdict::Accepted);
        assert_eq!(
            c.choose(&Value::from("guild_id")),
            Some(Choice::Constructed(Value::from("0")))
        );
    }

    #[test]
    fn the_declared_example_comes_first_then_the_default_each_only_when_accepted() {
        let c = constraints(serde_json::json!({
            "type": "string", "pattern": "^[0-9]+$", "example": "12", "default": "7"
        }));
        assert_eq!(
            c.choose(&Value::from("id")),
            Some(Choice::Example(Value::from("12")))
        );
        let c = constraints(serde_json::json!({
            "type": "string", "pattern": "^[0-9]+$", "example": "twelve", "default": "7"
        }));
        assert_eq!(
            c.choose(&Value::from("id")),
            Some(Choice::Default(Value::from("7")))
        );
        let c = constraints(serde_json::json!({
            "type": "string", "pattern": "^[0-9]+$", "example": "twelve", "default": "seven"
        }));
        assert_eq!(
            c.choose(&Value::from("id")),
            Some(Choice::Constructed(Value::from("0")))
        );
    }

    #[test]
    fn every_keyword_in_scope_rejects_and_a_constructed_value_satisfies_it() {
        let cases = [
            (
                serde_json::json!({"type": "string", "minLength": 12}),
                Value::from("id"),
                "minLength=12",
            ),
            (
                serde_json::json!({"type": "string", "maxLength": 3}),
                Value::from("name"),
                "maxLength=3",
            ),
            (
                serde_json::json!({"type": "string", "pattern": "^[A-Z]{2}-\\d{4}$"}),
                Value::from("code"),
                "pattern=^[A-Z]{2}-\\d{4}$",
            ),
            (
                serde_json::json!({"type": "string", "enum": ["on", "off"]}),
                Value::from("state"),
                "enum=[\"on\",\"off\"]",
            ),
            (
                serde_json::json!({"type": "string", "const": "fixed"}),
                Value::from("kind"),
                "const=\"fixed\"",
            ),
            (
                serde_json::json!({"type": "string", "format": "uuid"}),
                Value::from("id"),
                "format=uuid",
            ),
            (
                serde_json::json!({"type": "string", "format": "email"}),
                Value::from("email"),
                "format=email",
            ),
            (
                serde_json::json!({"type": "string", "format": "uri"}),
                Value::from("url"),
                "format=uri",
            ),
            (
                serde_json::json!({"type": "string", "format": "date"}),
                Value::from("day"),
                "format=date",
            ),
            (
                serde_json::json!({"type": "string", "format": "date-time"}),
                Value::from("at"),
                "format=date-time",
            ),
            (
                serde_json::json!({"type": "string", "format": "time"}),
                Value::from("at"),
                "format=time",
            ),
            (
                serde_json::json!({"type": "string", "format": "ipv4"}),
                Value::from("ip"),
                "format=ipv4",
            ),
            (
                serde_json::json!({"type": "string", "format": "ipv6"}),
                Value::from("ip"),
                "format=ipv6",
            ),
            (
                serde_json::json!({"type": "string", "format": "hostname"}),
                Value::from("host_name"),
                "format=hostname",
            ),
            (
                serde_json::json!({"type": "integer", "minimum": 5}),
                Value::from(1),
                "minimum=5",
            ),
            (
                serde_json::json!({"type": "integer", "maximum": 0}),
                Value::from(1),
                "maximum=0",
            ),
            (
                serde_json::json!({"type": "integer", "exclusiveMinimum": 1}),
                Value::from(1),
                "exclusiveMinimum=1",
            ),
            (
                serde_json::json!({"type": "integer", "minimum": 1, "exclusiveMinimum": true}),
                Value::from(1),
                "exclusiveMinimum=1",
            ),
            (
                serde_json::json!({"type": "integer", "exclusiveMaximum": 1}),
                Value::from(1),
                "exclusiveMaximum=1",
            ),
            (
                serde_json::json!({"type": "integer", "multipleOf": 10}),
                Value::from(1),
                "multipleOf=10",
            ),
            (
                serde_json::json!({"type": "integer", "enum": [4]}),
                Value::from(1),
                "enum=[4]",
            ),
            (
                serde_json::json!({"type": "number", "multipleOf": 0.25}),
                Value::from(1.1),
                "multipleOf=0.25",
            ),
            (
                serde_json::json!({"type": "integer", "format": "int32"}),
                Value::from(4_000_000_000_i64),
                "format=int32",
            ),
            (
                serde_json::json!({"type": "integer", "format": "int64"}),
                python_value("-9223372036854776000").unwrap(),
                "format=int64",
            ),
            (
                serde_json::json!({"type": "integer", "format": "int64"}),
                python_value("9223372036854776000").unwrap(),
                "format=int64",
            ),
            (
                serde_json::json!({"type": "array", "items": {"type": "string"}, "minItems": 2}),
                serde_json::json!(["a"]),
                "minItems=2",
            ),
            (
                serde_json::json!({"type": "array", "items": {"type": "string"}, "maxItems": 0}),
                serde_json::json!(["a"]),
                "maxItems=0",
            ),
        ];
        for (schema, fern, keyword) in cases {
            let c = constraints(schema.clone());
            assert_eq!(rejected_by(&c, fern.clone()), keyword, "{schema}");
            let choice = c
                .choose(&fern)
                .unwrap_or_else(|| panic!("no value for {schema}"));
            assert_eq!(
                c.verdict(choice.value()),
                Verdict::Accepted,
                "{schema}: {choice:?}"
            );
        }
    }

    #[test]
    fn distinct_items_are_deterministic_accepted_and_never_repeat() {
        let snowflake = constraints(serde_json::json!({"$ref": "#/components/schemas/Snowflake"}));
        assert_eq!(
            snowflake.distinct_items(&[Value::from("0")], 3),
            Some(vec![Value::from("0"), Value::from("1"), Value::from("10")])
        );
        let tags = constraints(serde_json::json!({"type": "string", "maxLength": 4}));
        assert_eq!(
            tags.distinct_items(&[Value::from("tags")], 2),
            Some(vec![Value::from("tags"), Value::from("tag2")])
        );
        let counts = constraints(serde_json::json!({"type": "integer", "maximum": 2}));
        assert_eq!(
            counts.distinct_items(&[Value::from(1)], 2),
            Some(vec![Value::from(1), Value::from(2)])
        );
        // Not enough distinct values, a format, or no first item: no padding.
        assert_eq!(counts.distinct_items(&[Value::from(1)], 3), None);
        let ids = constraints(serde_json::json!({"type": "string", "format": "uuid"}));
        assert_eq!(
            ids.distinct_items(&[Value::from(format_sample(Format::Uuid).unwrap())], 2),
            None
        );
        assert_eq!(tags.distinct_items(&[], 2), None);
    }

    #[test]
    fn construction_is_deterministic_and_respects_combined_constraints() {
        let schema = serde_json::json!({
            "type": "string", "pattern": "^[a-z]+$", "minLength": 5, "maxLength": 8
        });
        let first = constraints(schema.clone()).choose(&Value::from("id"));
        assert_eq!(first, constraints(schema).choose(&Value::from("id")));
        assert_eq!(first, Some(Choice::Constructed(Value::from("aaaaa"))));
    }

    #[test]
    fn what_crozier_cannot_decide_or_build_stays_a_residual() {
        // A lookahead the pattern reader cannot construct from.
        let c = constraints(serde_json::json!({"type": "string", "pattern": "^(?=x)[a-z]{3}$"}));
        assert_eq!(
            rejected_by(&c, Value::from("id")),
            "pattern=^(?=x)[a-z]{3}$"
        );
        assert_eq!(c.choose(&Value::from("id")), None);
        // Contradictory lengths admit no value.
        let c = constraints(serde_json::json!({"type": "string", "minLength": 5, "maxLength": 2}));
        assert_eq!(c.choose(&Value::from("id")), None);
        // Out-of-scope keywords neither reject nor block: `not` is one.
        let c = constraints(serde_json::json!({
            "type": "string", "pattern": "^[0-9]+$", "not": {"const": "0"}
        }));
        assert_eq!(c.verdict(&Value::from("0")), Verdict::Accepted);
        // A reference that does not resolve can reject but never accept.
        let c = constraints(serde_json::json!({
            "type": "string", "pattern": "^[0-9]+$", "allOf": [{"$ref": "#/components/schemas/Gone"}]
        }));
        assert_eq!(c.verdict(&Value::from("0")), Verdict::Undecided(None));
        assert_eq!(c.choose(&Value::from("id")), None);
    }

    #[test]
    fn a_url_byte_or_duration_format_rejects_a_placeholder_and_builds_a_valid_value() {
        for (format, accepted, rejected) in [
            (
                "url",
                &["https://example.com", "ftp://example.org/x?y#z"][..],
                &["url", "https://", "mailto:a@b.c", "/relative"][..],
            ),
            (
                "byte",
                &["c3RyaW5n", "", "YQ==", "YWI=", "data"][..],
                &["string", "value", "a===", "ab*c"][..],
            ),
            (
                "duration",
                &["P1D", "PT1H30M", "P2W", "P1Y2M3DT4H5M6S"][..],
                &["P", "PT", "1D", "P1H", "PT1D", "string", "P1DT"][..],
            ),
        ] {
            let c = constraints(json!({"type": "string", "format": format}));
            for value in accepted {
                assert_eq!(
                    c.verdict(&json!(value)),
                    Verdict::Accepted,
                    "{format} {value}"
                );
            }
            for value in rejected {
                assert!(
                    matches!(c.verdict(&json!(value)), Verdict::Rejected(_)),
                    "{format} {value}"
                );
            }
            let built = c.choose(&json!("string")).expect("a constructed value");
            assert_eq!(c.verdict(built.value()), Verdict::Accepted, "{format}");
        }
    }

    #[test]
    fn a_body_s_demands_name_the_fields_a_call_must_add() {
        let dir = tempfile::tempdir().expect("tempdir");
        let path = dir.path().join("openapi.json");
        std::fs::write(
            &path,
            r#"{"openapi": "3.0.3", "info": {"title": "t", "version": "1"}, "paths": {},
            "components": {"schemas": {"RunsCancel": {"type": "object",
                "properties": {"status": {"type": "string"}, "thread_id": {"type": "string"},
                    "run_ids": {"type": "array", "items": {"type": "string"}}},
                "oneOf": [{"required": ["status"]}, {"required": ["thread_id", "run_ids"]}]}}}}"#,
        )
        .expect("written");
        let doc: OpenApi = crate::openapi::load(&path).expect("loads");
        let body: Schema =
            serde_json::from_value(json!({"$ref": "#/components/schemas/RunsCancel"})).unwrap();
        let (demands, names) = BodyDemands::of(&body, &doc.components.schemas, false, true);
        assert_eq!(names, ["status", "thread_id", "run_ids"]);
        assert_eq!(demands.arms, [vec!["status"], vec!["thread_id", "run_ids"]]);
        let all = ["status", "thread_id", "run_ids"];
        let every = |_: &str| true;
        assert_eq!(demands.extra(&all, &[], &every), ["status"]);
        assert!(demands
            .extra(&all, &["thread_id", "run_ids"], &every)
            .is_empty());
        // An alternative naming no generated type goes first, so the call
        // reads the same under every enum setting.
        let unless_status = |name: &str| name != "status";
        assert_eq!(
            demands.extra(&all, &[], &unless_status),
            ["thread_id", "run_ids"]
        );
        // `minProperties` adds the first fields, in order; a required form
        // with no field shown adds its first.
        let min = BodyDemands {
            min_properties: 2,
            ..BodyDemands::default()
        };
        assert_eq!(min.extra(&all, &["run_ids"], &every), ["status"]);
        assert_eq!(min.extra(&all, &["run_ids"], &unless_status), ["thread_id"]);
        let form = BodyDemands {
            non_empty: true,
            ..BodyDemands::default()
        };
        assert_eq!(form.extra(&all, &[], &every), ["status"]);
        assert_eq!(form.extra(&all, &[], &unless_status), ["thread_id"]);
        assert!(form.extra(&all, &["run_ids"], &every).is_empty());
        // A body requiring a property is never empty.
        let required: Schema = serde_json::from_value(
            json!({"type": "object", "required": ["a"], "properties": {"a": {"type": "string"}}}),
        )
        .unwrap();
        assert!(
            BodyDemands::of(&required, &doc.components.schemas, true, true)
                .0
                .is_empty()
        );
    }

    #[test]
    fn a_scalar_one_of_admits_exactly_one_alternative_and_an_any_of_at_least_one() {
        // esp32-streamline-bridge's `source`: an IPv4 address or an `eli1-` id.
        let source = constraints(json!({"oneOf": [
            {"type": "string", "format": "ipv4"},
            {"type": "string", "pattern": "^eli1-[0-9a-f]{32}$"}
        ]}));
        assert_eq!(rejected_by(&source, json!("source")), "oneOf=2");
        let built = source.choose(&json!("source")).expect("a value");
        assert_eq!(built.value(), &json!("192.0.2.1"));
        // Two alternatives a value satisfies at once fail a `oneOf`.
        let both =
            constraints(json!({"oneOf": [{"type": "string"}, {"type": "string", "minLength": 1}]}));
        assert_eq!(rejected_by(&both, json!("ab")), "oneOf=2");
        // An `anyOf` takes either; one of a type no member admits is not read.
        let size = constraints(json!({"anyOf": [
            {"type": "string", "pattern": "^[0-9]+$"},
            {"type": "integer", "minimum": 0}
        ]}));
        assert_eq!(rejected_by(&size, json!("size")), "anyOf=2");
        assert_eq!(size.verdict(&json!(3)), Verdict::Accepted);
        assert_eq!(size.verdict(&json!(true)), Verdict::Accepted);
        // discord's integer `oneOf` of the one `const: 2`.
        let level = constraints(json!({"type": "integer", "oneOf": [{"const": 2}]}));
        assert_eq!(rejected_by(&level, json!(1)), "oneOf=1");
        assert_eq!(level.choose(&json!(1)).expect("a value").value(), &json!(2));
        // A member this reading cannot decide leaves the composition unread.
        let nested = ValueConstraints::of(
            &serde_json::from_value(
                json!({"oneOf": [{"not": {"type": "string"}}, {"type": "string"}]}),
            )
            .unwrap(),
            &indexmap::IndexMap::new(),
        );
        assert!(nested.is_none(), "{nested:?}");
    }

    #[test]
    fn every_keyword_reads_back_as_it_is_written() {
        let keywords = [
            Keyword::Enum(vec![Value::from("a"), Value::from(2)]),
            Keyword::Const(Value::from("x=y")),
            Keyword::Pattern("^a=b\\t$".to_string()),
            Keyword::MinLength(3),
            Keyword::MaxLength(4),
            Keyword::Format(Format::DateTime),
            Keyword::Minimum(Bound::new(-2.5).unwrap()),
            Keyword::Maximum(Bound::new(10.0).unwrap()),
            Keyword::ExclusiveMinimum(Bound::new(0.0).unwrap()),
            Keyword::ExclusiveMaximum(Bound::new(1e3).unwrap()),
            Keyword::MultipleOf(Step::new(0.25).unwrap()),
            Keyword::MinItems(2),
            Keyword::MaxItems(0),
            Keyword::OneOf(2),
            Keyword::AnyOf(3),
            Keyword::AllOf(2),
            Keyword::UniqueItems,
            Keyword::Format(Format::Url),
            Keyword::Format(Format::Byte),
            Keyword::Format(Format::Duration),
        ];
        let mut named = std::collections::BTreeSet::new();
        for keyword in keywords {
            assert_eq!(
                Keyword::parse(&keyword.to_string()),
                Some(keyword.clone()),
                "{keyword}"
            );
            named.insert(keyword.to_string().split_once('=').unwrap().0.to_owned());
        }
        // Every keyword the enum spells is one of `NAMES`, and every name one
        // the enum spells.
        assert_eq!(
            named,
            Keyword::NAMES
                .iter()
                .map(|name| (*name).to_owned())
                .collect()
        );
        for text in [
            "pattern",
            "minLength=-1",
            "format=snowflake",
            "tooLong=3",
            "multipleOf=0",
            "multipleOf=-2",
            "minimum=inf",
        ] {
            assert_eq!(Keyword::parse(text), None, "{text}");
        }
    }

    #[test]
    fn a_record_line_with_an_escape_it_never_writes_is_refused() {
        let line = "README.md\t3\tid\t\"id\"\t\"0\"\tpattern=^\\\\d$\tschema-rejected-name-example\trepaired";
        let value = ExampleValue::parse(line).expect("a record line");
        assert_eq!(
            value.finding.constraint,
            Keyword::Pattern("^\\d$".to_string())
        );
        assert_eq!(ExampleValue::parse(&value.render()), Some(value));
        for broken in [line.replace("^\\\\d$", "^\\d$"), format!("{line}\\")] {
            assert_eq!(ExampleValue::parse(&broken), None, "{broken}");
        }
        assert_eq!(ExampleValue::parse(&line.replace("\t3\t", "\t0\t")), None);
    }

    #[test]
    fn integers_past_doubles_and_nested_values_compare_exactly() {
        let near = serde_json::from_str::<Value>("9007199254740993").unwrap();
        let rounded = serde_json::from_str::<Value>("9007199254740992").unwrap();
        assert!(!json_equal(&near, &rounded));
        assert!(json_equal(&Value::from(1), &Value::from(1.0)));
        assert!(json_equal(
            &serde_json::json!({"a": [1, 2.0]}),
            &serde_json::json!({"a": [1.0, 2]})
        ));
        assert!(!json_equal(
            &serde_json::json!([1]),
            &serde_json::json!([1, 1])
        ));
    }

    #[test]
    fn python_literals_read_as_the_json_values_they_stand_for() {
        assert_eq!(python_value("\"guild_id\""), Some(Value::from("guild_id")));
        assert_eq!(python_value("\"You\\'ll\""), Some(Value::from("You'll")));
        assert_eq!(python_value("1000000"), Some(Value::from(1_000_000)));
        assert_eq!(python_value("1.1"), Some(Value::from(1.1)));
        assert_eq!(python_value("True"), Some(Value::Bool(true)));
        assert_eq!(python_value("'\"a\"'"), Some(Value::from("\"a\"")));
        assert_eq!(
            python_value("\"tab\\there\""),
            Some(Value::from("tab\there"))
        );
        assert_eq!(python_value("Kind.A"), None);
        assert_eq!(python_value("b\"string\""), None);
    }

    #[test]
    fn a_schema_admits_nothing_only_when_every_allowed_value_is_ruled_out() {
        // An integer whose enum lists only strings accepts no number.
        let c = constraints(serde_json::json!({"type": "integer", "format": "int32",
            "enum": ["0 (Default)", "2 (ShrunkBlob)"]}));
        assert!(c.admits_nothing(&Value::from(1)));
        // Each member rejected by an in-scope keyword or excluded by a `not`.
        let c = constraints(serde_json::json!({"type": "string",
            "enum": ["slack", "flood", "ebb"], "maxLength": 4,
            "pattern": "^(?!slack$).*$", "not": {"enum": ["ebb"]}}));
        assert!(c.admits_nothing(&Value::from("slack")));
        // A member left over, an unread `not`, no enum, or an incomplete view
        // proves nothing.
        for schema in [
            serde_json::json!({"type": "string", "enum": ["slack", "flood", "ebb"],
                "maxLength": 4, "pattern": "^(?!slack$).*$"}),
            serde_json::json!({"type": "string", "enum": ["slack", "flood", "ebb"],
                "maxLength": 4, "pattern": "^(?!slack$).*$",
                "not": {"enum": ["ebb"], "minLength": 9}}),
            serde_json::json!({"type": "string", "maxLength": 0, "minLength": 1}),
            serde_json::json!({"enum": ["x"], "pattern": "^y$",
                "allOf": [{"$ref": "#/components/schemas/Missing"}]}),
        ] {
            assert!(
                !constraints(schema.clone()).admits_nothing(&Value::from("x")),
                "{schema}"
            );
        }
    }

    fn seed(schema: serde_json::Value, components: serde_json::Value) -> Option<Value> {
        let doc: OpenApi = serde_json::from_value(serde_json::json!({
            "openapi": "3.1.0",
            "info": {"title": "t", "version": "1"},
            "paths": {},
            "components": {"schemas": components}
        }))
        .unwrap();
        let schema: Schema = serde_json::from_value(schema).unwrap();
        seed_of(&schema, &doc.components.schemas, 0)
    }

    #[test]
    fn a_seed_is_built_from_the_schema_s_own_shape_and_satisfies_it() {
        let none = serde_json::json!({});
        let cases = [
            (
                serde_json::json!({"type": "array", "items": false, "minItems": 2,
                    "prefixItems": [{"type": "number", "minimum": 5},
                        {"type": ["string", "null"]}, {"enum": ["a", "b"], "not": {"const": "a"}}]}),
                serde_json::json!([5.0, null, "b"]),
            ),
            (
                serde_json::json!({"type": "array", "minItems": 3, "items": {"type": "integer",
                    "multipleOf": 4}}),
                serde_json::json!([4, 4, 4]),
            ),
            (
                serde_json::json!({"type": "array", "items": {"anyOf": [
                    {"type": "string", "format": "date-time"}, {"type": "null"}]}}),
                serde_json::json!([null]),
            ),
            (
                serde_json::json!({"type": "object", "required": ["field", "op"], "properties": {
                    "field": {"type": "string", "minLength": 7},
                    "op": {"type": "string", "enum": ["eq", "ne"]},
                    "note": {"type": "string"}}}),
                serde_json::json!({"field": "apricot", "op": "eq"}),
            ),
            (serde_json::json!({}), serde_json::json!({"key": "value"})),
        ];
        for (schema, expected) in cases {
            assert_eq!(
                seed(schema.clone(), none.clone()),
                Some(expected),
                "{schema}"
            );
        }
        // A union seeds its inline member before a reference, and a reference
        // already being built seeds nothing.
        let components = serde_json::json!({"Node": {"type": "object", "required": ["children"],
        "properties": {"children": {"type": "array", "minItems": 1, "items": {"anyOf": [
            {"$ref": "#/components/schemas/Node"},
            {"type": "object", "required": ["leaf"], "properties": {"leaf": {"type": "boolean"}}}
        ]}}}}});
        assert_eq!(
            seed(
                serde_json::json!({"$ref": "#/components/schemas/Node"}),
                components
            ),
            Some(serde_json::json!({"children": [{"leaf": true}]}))
        );
        // No shape builds a value for an `allOf` object, an unresolved
        // reference, or a schema whose keywords contradict.
        for schema in [
            serde_json::json!({"type": "object", "allOf": [{"type": "object"}]}),
            serde_json::json!({"$ref": "#/components/schemas/Missing"}),
            serde_json::json!({"type": "array", "items": {"type": "string",
                "minLength": 3, "maxLength": 1}}),
        ] {
            assert_eq!(seed(schema.clone(), none.clone()), None, "{schema}");
        }
    }
}
