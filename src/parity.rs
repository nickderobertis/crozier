//! The comparison engine: how crozier's output tree is compared with a
//! **reference** tree that has the shape of Fern's Python SDK output.
//!
//! crozier's contract is that its output equals the reference once the
//! comparison's mechanics have run and the departures in
//! [`crate::departures`]' catalog are applied — here, and nowhere else.
//! `crozier compare` and every golden comparison in crozier's own test suite
//! call this engine with that one catalog, so "matches" has one definition.
//!
//! A file present on both sides ([`compare_file`]) is compared in four steps:
//!
//! 1. **Mechanics** that keep every line where it is: a `.py` file's Python
//!    comments are stripped ([`crate::strip_python_comments`]), leaving a
//!    comment-only line blank. Comments are outside the compared output — the
//!    committed goldens hold none — so this records no departure.
//! 2. **Region rules**: catalog rules that recognise exact constructs (the
//!    `generatorConfig` block of `.fern/metadata.json`, an `__init__.py`'s
//!    `TYPE_CHECKING` imports in another order) replaces crozier's region with
//!    Fern's. Independent regions compose; overlapping or non-progressing
//!    applications are refused, and untouched lines retain their source indices.
//! 3. **Line rules**: the two sides' lines are aligned (a longest common
//!    subsequence), and inside each run of differing lines a catalog rule may
//!    pair one Fern line with the crozier line aligned to it, or account for a
//!    line only crozier writes. Each line it accounts for is replaced with
//!    Fern's.
//! 4. **The verdict**: crozier's text with every applied departure replaced is
//!    compared with the reference's, an `__init__.py` without its leading blank
//!    lines on both sides (the lines its differing header comments leave). Any
//!    difference no rule explained remains, so the file fails — even on a line
//!    or in a file where a departure applied.
//!
//! Every departure applied is reported by catalog id, file and crozier's
//! 1-based line: the first line of crozier's replacement, or, where crozier
//! writes no line, the line before which Fern's stand.
//!
//! The tree rules ([`compare_trees`]): the comparison is bidirectional (a file
//! on only one side is a difference unless a catalog file rule accounts for it
//! — reported as the whole file, [`Location::WholeFile`]), a symbolic link on either side is refused
//! rather than followed, and the `.crozier-fern-golden.json` provenance record a
//! committed golden carries is not part of either tree. A rule that reads the
//! trees (which classes each defines) sees them whole.
//!
//! A committed golden is already comment-stripped; a live reference is not. The
//! comment strip is idempotent over every committed golden (pinned by this
//! module's tests), so stripping both sides serves both inputs with one rule.

use std::collections::BTreeSet;
use std::num::NonZeroUsize;
use std::path::Path;

use crate::departures::{self, Context, Pair};

pub use crate::departures::Side;
use crate::strip_python_comments;

pub use crate::departures::FERN_METADATA;

/// The provenance record a committed golden tree carries beside the reference
/// output. It is not reference output, so neither side's walk includes it.
pub const PROVENANCE_FILE: &str = ".crozier-fern-golden.json";

/// One departure the engine applied in a file: crozier's 1-based line and the
/// catalog id.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
pub struct FileDeparture {
    /// crozier's 1-based line where the departure starts.
    pub line: NonZeroUsize,
    /// The catalog entry's id.
    pub id: &'static str,
}

/// How one file pair compared.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct FileComparison {
    /// Every departure applied, in line order.
    pub departures: Vec<FileDeparture>,
    /// `None` when the pair matches; otherwise the `(reference, crozier)` texts
    /// the verdict compared, with every departure applied.
    pub residual: Option<(String, String)>,
}

impl FileComparison {
    /// Whether the pair matches once its departures are applied.
    #[must_use]
    pub fn matches(&self) -> bool {
        self.residual.is_none()
    }

    /// The unified diff of what still differs (`-` reference, `+` crozier), or
    /// `None` when the pair matches.
    #[must_use]
    pub fn diff(&self) -> Option<String> {
        self.residual
            .as_ref()
            .and_then(|(reference, crozier)| unified_diff(reference, crozier))
    }
}

/// `text` after the line-preserving mechanics for `rel`: a `.py` file's
/// comments stripped.
fn mechanics(rel: &str, text: &str) -> String {
    if rel.ends_with(".py") {
        strip_python_comments(text)
    } else {
        text.to_string()
    }
}

/// `text` as the verdict compares it: an `__init__.py` without its leading
/// blank lines, which are where its header comments stood.
fn verdict_text<'t>(rel: &str, text: &'t str) -> &'t str {
    if rel != "__init__.py" && !rel.ends_with("/__init__.py") {
        return text;
    }
    let mut rest = text;
    while let Some((line, after)) = rest.split_once('\n') {
        if !line.trim().is_empty() {
            break;
        }
        rest = after;
    }
    rest
}

/// Compare crozier's file `rel` with the reference's under the steps in the
/// module docs, with `context` describing the trees they belong to.
///
/// # Errors
///
/// When a rule cannot be applied: `ruff` cannot be run, or rejects the input.
pub fn compare_file(
    context: &Context,
    rel: &str,
    crozier: &str,
    reference: &str,
) -> Result<FileComparison, String> {
    compare_file_with_origins(context, rel, crozier, reference).map(|result| result.comparison)
}

/// A comparison and the original positions of its unexplained generated lines.
#[derive(Debug, Clone)]
pub struct FileComparisonWithOrigins {
    /// The ordinary verdict and departure ledger entries.
    pub comparison: FileComparison,
    /// Source positions retained across length-changing region replacements.
    pub unexplained_original_lines: Vec<NonZeroUsize>,
    /// For each of crozier's lines (0-based), the reference line (0-based) the
    /// comparison paired it with: an equal line, or one a line rule accounts
    /// for. `None` for a line a region replaced or nothing paired.
    pub reference_lines: Vec<Option<usize>>,
}

impl FileComparisonWithOrigins {
    /// Render the ordinary diff with explicit original generated-line positions.
    #[must_use]
    pub fn diff(&self) -> Option<String> {
        self.comparison.diff().map(|mut diff| {
            if !self.unexplained_original_lines.is_empty() {
                let positions = self
                    .unexplained_original_lines
                    .iter()
                    .map(ToString::to_string)
                    .collect::<Vec<_>>()
                    .join(", ");
                diff.push_str(&format!(
                    "\nUnexplained original crozier line(s): {positions}\n"
                ));
            }
            diff
        })
    }
}

/// Compare a file while preserving source positions for mismatch reporting.
///
/// # Errors
///
/// Returns the same rule failures as [`compare_file`], including invalid regions.
pub fn compare_file_with_origins(
    context: &Context,
    rel: &str,
    crozier: &str,
    reference: &str,
) -> Result<FileComparisonWithOrigins, String> {
    compare_file_using_regions(
        context,
        rel,
        crozier,
        reference,
        &rules_of(|rule| rule.region),
    )
}

fn compare_file_using_regions(
    context: &Context,
    rel: &str,
    crozier: &str,
    reference: &str,
    region_rules: &[(&'static str, departures::RegionRule)],
) -> Result<FileComparisonWithOrigins, String> {
    if crozier == reference {
        // What the mechanics would leave equal, every line pairs with itself.
        return Ok(FileComparisonWithOrigins {
            comparison: FileComparison {
                departures: Vec::new(),
                residual: None,
            },
            unexplained_original_lines: Vec::new(),
            reference_lines: (0..crozier.split('\n').count()).map(Some).collect(),
        });
    }
    let (crozier, reference) = (mechanics(rel, crozier), mechanics(rel, reference));
    if verdict_text(rel, &crozier) == verdict_text(rel, &reference) {
        // Equal once leading blank lines are dropped: pair the rest from the end.
        let (lines, others) = (crozier.split('\n').count(), reference.split('\n').count());
        return Ok(FileComparisonWithOrigins {
            comparison: FileComparison {
                departures: Vec::new(),
                residual: None,
            },
            unexplained_original_lines: Vec::new(),
            reference_lines: (0..lines)
                .map(|line| (line + others).checked_sub(lines))
                .collect(),
        });
    }
    let fern: Vec<&str> = reference.split('\n').collect();
    let original: Vec<&str> = crozier.split('\n').collect();
    let pair = Pair {
        rel,
        fern: &fern,
        crozier: &original,
        context,
    };
    let (lines, mut departures, region_lines) = apply_regions(&pair, region_rules)?;

    // Line rules, inside each run of lines the alignment leaves unpaired.
    let line_rules = rules_of(|rule| rule.line);
    let added_rules = rules_of(|rule| rule.added);
    let added_at_rules = rules_of(|rule| rule.added_at);
    let current: Vec<&str> = lines.iter().map(|(line, _)| *line).collect();
    let line_rule = |i: usize, j: usize| -> Option<(&'static str, usize)> {
        let origin = lines[j].1?;
        line_rules
            .iter()
            .find(|(_, holds)| holds(&pair, fern[i], current[j]))
            .map(|(id, _)| (*id, origin))
    };
    let added_rule = |j: usize| -> Option<(&'static str, usize)> {
        let origin = lines[j].1?;
        added_rules
            .iter()
            .find(|(_, holds)| holds(&pair, current[j]))
            .map(|(id, _)| *id)
            .or_else(|| {
                added_at_rules
                    .iter()
                    .find(|(_, holds)| holds(&pair, origin))
                    .map(|(id, _)| *id)
            })
            .map(|id| (id, origin))
    };
    let mut result: Vec<&str> = Vec::with_capacity(current.len());
    let mut unexplained = BTreeSet::new();
    let mut reference_lines = vec![None; original.len()];
    for (origin, reference) in region_lines {
        reference_lines[origin] = Some(reference);
    }
    let ops = align_lines(&fern, &current);
    let mut index = 0;
    while index < ops.len() {
        if let Op::Equal(i, j) = ops[index] {
            if let Some(origin) = lines[j].1 {
                reference_lines[origin] = Some(i);
            }
            result.push(current[j]);
            index += 1;
            continue;
        }
        let (mut removed, mut added) = (Vec::new(), Vec::new());
        while let Some(op) = ops.get(index) {
            match *op {
                Op::Delete(i) => removed.push(i),
                Op::Insert(j) => added.push(j),
                Op::Equal(..) => break,
            }
            index += 1;
        }
        let inner = align(removed.len(), added.len(), |a, b| {
            line_rule(removed[a], added[b]).is_some()
        });
        for op in inner {
            let (claimed, kept) = match op {
                Op::Equal(a, b) => (line_rule(removed[a], added[b]), Some(fern[removed[a]])),
                Op::Delete(_) => (None, None),
                Op::Insert(b) => match added_rule(added[b]) {
                    Some(claimed) => (Some(claimed), None),
                    None => (None, Some(current[added[b]])),
                },
            };
            if let (Op::Equal(a, _), Some((_, origin))) = (op, claimed) {
                reference_lines[origin] = Some(removed[a]);
            }
            if let Some((id, origin)) = claimed {
                departures.push(FileDeparture {
                    line: NonZeroUsize::MIN.saturating_add(origin),
                    id,
                });
            }
            if claimed.is_none() {
                if let Op::Insert(b) = op {
                    if let Some(origin) = lines[added[b]].1 {
                        unexplained.insert(NonZeroUsize::MIN.saturating_add(origin));
                    }
                }
            }
            result.extend(kept);
        }
    }
    departures.sort();
    let applied = result.join("\n");
    let (reference, applied) = (verdict_text(rel, &reference), verdict_text(rel, &applied));
    Ok(FileComparisonWithOrigins {
        comparison: FileComparison {
            departures,
            residual: (reference != applied).then(|| (reference.to_string(), applied.to_string())),
        },
        unexplained_original_lines: unexplained.into_iter().collect(),
        reference_lines,
    })
}

type OriginLines<'a> = Vec<(&'a str, Option<usize>)>;

/// Each crozier line (by origin) a region replaced, paired from the region's
/// start with the reference line at the same place, as far as both reach.
type RegionLines = Vec<(usize, usize)>;

fn apply_regions<'a>(
    pair: &Pair<'a>,
    rules: &[(&'static str, departures::RegionRule)],
) -> Result<(OriginLines<'a>, Vec<FileDeparture>, RegionLines), String> {
    let mut lines: OriginLines<'a> = pair
        .crozier
        .iter()
        .enumerate()
        .map(|(index, line)| (*line, Some(index)))
        .collect();
    let mut applied = Vec::new();
    let mut region_lines = Vec::new();
    let mut seen = BTreeSet::new();
    let mut claimed_reference = BTreeSet::new();
    loop {
        let current: Vec<_> = lines.iter().map(|(line, _)| *line).collect();
        if current == pair.fern {
            return Ok((lines, applied, region_lines));
        }
        let current_pair = Pair {
            rel: pair.rel,
            fern: pair.fern,
            crozier: &current,
            context: pair.context,
        };
        let mut changed = false;
        for (id, rule) in rules {
            let Some(region) = rule(&current_pair)? else {
                continue;
            };
            // llmlint: ignore-block[changed_behavior_has_e2e] Only compiled RegionRule callbacks supply these ranges; CLI documents cannot inject them. invalid_callback_ranges_are_refused_by_the_comparison_engine and repeated_callback_attempt_is_refused_by_the_comparison_engine drive the actual engine with faulty callbacks.
            let before = current
                .get(region.crozier.clone())
                .ok_or_else(|| format!("{id}: invalid crozier region"))?;
            let after = pair
                .fern
                .get(region.fern.clone())
                .ok_or_else(|| format!("{id}: invalid reference region"))?;
            if before == after {
                return Err(format!("{id}: non-progressing departure region"));
            }
            // llmlint: ignore-end[changed_behavior_has_e2e]
            let origins = &lines[region.crozier.clone()];
            let origin = origins
                .first()
                .and_then(|(_, index)| *index)
                .or_else(|| origins.iter().find_map(|(_, index)| *index))
                .or_else(|| {
                    lines
                        .get(region.crozier.start)
                        .and_then(|(_, index)| *index)
                })
                .unwrap_or(pair.crozier.len());
            let identity = (*id, origin, before.to_vec(), after.to_vec());
            // llmlint: ignore-block[changed_behavior_has_e2e] This defence-in-depth identity check is unreachable by construction when overlap or non-progress refuses first. repeated_callback_attempt_is_refused_by_the_comparison_engine proves a repeat is refused; CLI comparisons use only compiled callbacks and cannot inject this fault.
            if !seen.insert(identity) {
                return Err(format!("{id}: repeated departure region"));
            }
            // llmlint: ignore-end[changed_behavior_has_e2e]
            let mut replacement = Vec::new();
            let mut reference_changes = Vec::new();
            for operation in align(after.len(), before.len(), |i, j| after[i] == before[j]) {
                match operation {
                    Op::Equal(i, j) => replacement.push((after[i], origins[j].1)),
                    Op::Delete(i) => {
                        let index = region.fern.start + i;
                        if claimed_reference.contains(&index) {
                            return Err(format!("{id}: overlapping reference departure region"));
                        }
                        reference_changes.push(index);
                        replacement.push((after[i], None));
                    }
                    Op::Insert(j) if origins[j].1.is_none() => {
                        return Err(format!("{id}: overlapping departure region"));
                    }
                    Op::Insert(_) => {}
                }
            }
            claimed_reference.extend(reference_changes);
            // A region's lines pair from its start, as far as the shorter side
            // reaches: a one-line region pairs whole, a padded list's first
            // line with Fern's.
            region_lines.extend(
                origins
                    .iter()
                    .zip(region.fern.clone())
                    .filter_map(|((_, origin), reference)| origin.map(|o| (o, reference))),
            );
            lines.splice(region.crozier.clone(), replacement);
            applied.push(FileDeparture {
                line: NonZeroUsize::MIN.saturating_add(origin),
                id,
            });
            changed = true;
            break;
        }
        if !changed {
            return Ok((lines, applied, region_lines));
        }
    }
}

/// The catalog entry whose file rule accounts for `rel`, a file only `side`
/// has, with `context` describing the two trees.
#[must_use]
pub fn file_departure(context: &Context, rel: &str, side: Side) -> Option<&'static str> {
    rules_of(|rule| rule.file)
        .into_iter()
        .find(|(_, holds)| holds(context, rel, side))
        .map(|(id, _)| id)
}

/// The catalog's rules of one shape, each with its id, in catalog order.
fn rules_of<F>(shape: impl Fn(departures::Rule) -> Option<F>) -> Vec<(&'static str, F)> {
    departures::RULE_IDS
        .iter()
        .filter(|id| departures::find(id).is_some())
        .filter_map(|id| shape(departures::rule(id)?).map(|found| (*id, found)))
        .collect()
}

/// One step of an alignment of two sequences.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub(crate) enum Op {
    /// The left item `.0` pairs with the right item `.1`.
    Equal(usize, usize),
    /// The left item is unpaired.
    Delete(usize),
    /// The right item is unpaired.
    Insert(usize),
}

/// The most cells [`align`]'s table may hold before [`align_lines`] splits the
/// middle at anchors first: every comparison under it aligns exactly as
/// before, and one over it — a 20,000-line module whose worked examples
/// differ from top to bottom — does not need gigabytes.
const MAX_TABLE_CELLS: usize = 16_000_000;

/// [`align`] of two texts' lines by equality. Where the table would exceed
/// [`MAX_TABLE_CELLS`], the lines occurring exactly once on each side and
/// pairing in order (the longest increasing run of them, patience-diff style)
/// anchor the alignment, and only the gaps between anchors are aligned by
/// table; a gap still too large is aligned positionally.
pub(crate) fn align_lines(left: &[&str], right: &[&str]) -> Vec<Op> {
    let (n, m) = (left.len(), right.len());
    // Each distinct line as a number, so the table compares numbers, not text.
    let mut numbers: std::collections::HashMap<&str, usize> = std::collections::HashMap::new();
    let mut number = |line| {
        let next = numbers.len();
        *numbers.entry(line).or_insert(next)
    };
    let numbered_left: Vec<usize> = left.iter().map(|line| number(*line)).collect();
    let numbered_right: Vec<usize> = right.iter().map(|line| number(*line)).collect();
    let pairs = |i: usize, j: usize| numbered_left[i] == numbered_right[j];
    if n.saturating_mul(m) <= MAX_TABLE_CELLS {
        return align(n, m, pairs);
    }
    let mut counts: std::collections::HashMap<&str, (usize, usize, usize, usize)> =
        std::collections::HashMap::new();
    for (i, line) in left.iter().enumerate() {
        let entry = counts.entry(line).or_insert((0, 0, 0, 0));
        entry.0 += 1;
        entry.2 = i;
    }
    for (j, line) in right.iter().enumerate() {
        let entry = counts.entry(line).or_insert((0, 0, 0, 0));
        entry.1 += 1;
        entry.3 = j;
    }
    let mut unique: Vec<(usize, usize)> = counts
        .values()
        .filter(|(l, r, _, _)| *l == 1 && *r == 1)
        .map(|(_, _, i, j)| (*i, *j))
        .collect();
    unique.sort_unstable();
    // The longest run of those pairs increasing on both sides.
    let mut tails: Vec<usize> = Vec::new();
    let mut previous = vec![None; unique.len()];
    for (index, &(_, j)) in unique.iter().enumerate() {
        let at = tails.partition_point(|&tail| unique[tail].1 < j);
        if at > 0 {
            previous[index] = Some(tails[at - 1]);
        }
        if at == tails.len() {
            tails.push(index);
        } else {
            tails[at] = index;
        }
    }
    let mut anchors = Vec::new();
    let mut cursor = tails.last().copied();
    while let Some(index) = cursor {
        anchors.push(unique[index]);
        cursor = previous[index];
    }
    anchors.reverse();
    let mut ops = Vec::new();
    let (mut i0, mut j0) = (0, 0);
    for (i1, j1) in anchors.into_iter().chain(std::iter::once((n, m))) {
        let (rows, cols) = (i1 - i0, j1 - j0);
        let gap = if rows.saturating_mul(cols) <= MAX_TABLE_CELLS {
            align(rows, cols, |i, j| pairs(i0 + i, j0 + j))
        } else {
            let shared = rows.min(cols);
            let mut gap: Vec<Op> = (0..shared)
                .flat_map(|k| {
                    if pairs(i0 + k, j0 + k) {
                        vec![Op::Equal(k, k)]
                    } else {
                        vec![Op::Delete(k), Op::Insert(k)]
                    }
                })
                .collect();
            gap.extend((shared..rows).map(Op::Delete));
            gap.extend((shared..cols).map(Op::Insert));
            gap
        };
        ops.extend(gap.into_iter().map(|op| match op {
            Op::Equal(i, j) => Op::Equal(i0 + i, j0 + j),
            Op::Delete(i) => Op::Delete(i0 + i),
            Op::Insert(j) => Op::Insert(j0 + j),
        }));
        if i1 < n {
            ops.push(Op::Equal(i1, j1));
        }
        (i0, j0) = (i1 + 1, j1 + 1);
    }
    ops
}

/// A longest-common-subsequence alignment of a left sequence of `n` items with
/// a right one of `m`, where `pairs(i, j)` says whether left `i` may pair with
/// right `j`. Common leading and trailing runs are paired first, so only the
/// middle pays the quadratic table.
fn align(n: usize, m: usize, pairs: impl Fn(usize, usize) -> bool) -> Vec<Op> {
    let mut prefix = 0;
    while prefix < n && prefix < m && pairs(prefix, prefix) {
        prefix += 1;
    }
    let mut suffix = 0;
    while suffix < n - prefix && suffix < m - prefix && pairs(n - 1 - suffix, m - 1 - suffix) {
        suffix += 1;
    }
    let (rows, cols) = (n - prefix - suffix, m - prefix - suffix);
    let mut ops: Vec<Op> = (0..prefix).map(|k| Op::Equal(k, k)).collect();

    // Longest-common-subsequence lengths, filled from the bottom-right.
    let mut lcs = vec![vec![0u32; cols + 1]; rows + 1];
    for i in (0..rows).rev() {
        let (above, below) = lcs.split_at_mut(i + 1);
        let (row, next) = (&mut above[i], &below[0]);
        let (mut right, mut diagonal) = (0, 0);
        for (j, (cell, &down)) in row.iter_mut().zip(next).enumerate().rev().skip(1) {
            *cell = if pairs(prefix + i, prefix + j) {
                diagonal + 1
            } else {
                down.max(right)
            };
            (right, diagonal) = (*cell, down);
        }
    }
    let (mut i, mut j) = (0usize, 0usize);
    while i < rows && j < cols {
        if lcs[i][j] == lcs[i + 1][j + 1] + 1 && pairs(prefix + i, prefix + j) {
            ops.push(Op::Equal(prefix + i, prefix + j));
            i += 1;
            j += 1;
        } else if lcs[i + 1][j] >= lcs[i][j + 1] {
            ops.push(Op::Delete(prefix + i));
            i += 1;
        } else {
            ops.push(Op::Insert(prefix + j));
            j += 1;
        }
    }
    ops.extend((i..rows).map(|i| Op::Delete(prefix + i)));
    ops.extend((j..cols).map(|j| Op::Insert(prefix + j)));
    ops.extend((0..suffix).map(|k| Op::Equal(n - suffix + k, m - suffix + k)));
    ops
}

/// A minimal unified-style line diff of two already-normalized texts,
/// dependency-free. Lines only in `reference` are prefixed `-`, only in `crozier`
/// `+`, shared lines a space; runs of unchanged lines beyond `CONTEXT` around each
/// change collapse to a `⋮ (N unchanged line(s))` marker so a one-line drift in a
/// large file prints a few lines, not the whole file. Returns `None` when the two
/// are byte-identical.
#[must_use]
pub fn unified_diff(reference: &str, crozier: &str) -> Option<String> {
    if reference == crozier {
        return None;
    }
    const CONTEXT: usize = 3;
    let a: Vec<&str> = reference.lines().collect();
    let b: Vec<&str> = crozier.lines().collect();
    let ops: Vec<(char, &str)> = align(a.len(), b.len(), |i, j| a[i] == b[j])
        .into_iter()
        .map(|op| match op {
            Op::Equal(i, _) => (' ', a[i]),
            Op::Delete(i) => ('-', a[i]),
            Op::Insert(j) => ('+', b[j]),
        })
        .collect();

    // Keep every change, plus CONTEXT unchanged lines on each side; collapse the rest.
    let keep: Vec<bool> = (0..ops.len())
        .map(|k| {
            let lo = k.saturating_sub(CONTEXT);
            let hi = (k + CONTEXT).min(ops.len() - 1);
            (lo..=hi).any(|x| ops[x].0 != ' ')
        })
        .collect();

    let mut out = String::new();
    let mut elided = 0usize;
    for (k, (sign, line)) in ops.iter().enumerate() {
        if keep[k] {
            if elided > 0 {
                out.push_str(&format!("      ⋮ ({elided} unchanged line(s))\n"));
                elided = 0;
            }
            out.push(*sign);
            out.push(' ');
            out.push_str(line);
            out.push('\n');
        } else {
            elided += 1;
        }
    }
    if elided > 0 {
        out.push_str(&format!("      ⋮ ({elided} unchanged line(s))\n"));
    }
    Some(out)
}

/// Every file under `root`, as `/`-separated paths relative to `root`, sorted.
/// A symbolic link anywhere (the root included) is refused rather than followed,
/// and the [`PROVENANCE_FILE`] at the root is skipped. A missing root is empty.
///
/// # Errors
///
/// On a symbolic link or an unreadable directory.
pub fn walk_files(root: &Path) -> Result<Vec<String>, String> {
    fn rec(base: &Path, dir: &Path, out: &mut Vec<String>) -> Result<(), String> {
        let mut entries = Vec::new();
        let directory = std::fs::read_dir(dir)
            .map_err(|error| format!("read_dir {}: {error}", dir.display()))?;
        for entry in directory {
            entries.push(
                entry
                    .map_err(|error| format!("read_dir entry in {}: {error}", dir.display()))?
                    .path(),
            );
        }
        entries.sort();
        for path in entries {
            let metadata = std::fs::symlink_metadata(&path)
                .map_err(|error| format!("metadata {}: {error}", path.display()))?;
            if metadata.file_type().is_symlink() {
                return Err(format!(
                    "refusing to follow symbolic link while walking {}",
                    path.display()
                ));
            }
            if metadata.is_dir() {
                rec(base, &path, out)?;
            } else {
                let rel = path.strip_prefix(base).map_err(|error| {
                    format!(
                        "{} is not below {}: {error}",
                        path.display(),
                        base.display()
                    )
                })?;
                let rel = rel.to_string_lossy().replace('\\', "/");
                // Automation provenance is committed atomically inside a golden
                // directory, but it is not reference output and crozier must not
                // be expected to emit it.
                if rel != PROVENANCE_FILE {
                    out.push(rel);
                }
            }
        }
        Ok(())
    }
    let mut out = Vec::new();
    if root.is_symlink() {
        return Err(format!(
            "refusing to follow symbolic link while walking {}",
            root.display()
        ));
    }
    if root.is_dir() {
        rec(root, root, &mut out)?;
    }
    Ok(out)
}

/// How one path differs between the reference and crozier's tree.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Difference {
    /// The reference has the file; crozier did not emit it.
    OnlyInReference,
    /// crozier emitted the file; the reference has none.
    OnlyInCrozier,
    /// Both are text and differ once the departures are applied; the unified
    /// diff (`-` reference, `+` crozier) when it was asked for.
    Text(Option<String>),
    /// At least one side is not UTF-8 and the raw bytes differ.
    Binary {
        /// The reference file's length in bytes.
        reference: usize,
        /// crozier's file's length in bytes.
        crozier: usize,
    },
    /// The pair could not be read or compared.
    Processing(String),
}

/// One departure applied in a tree comparison.
#[derive(Debug, Clone, PartialEq, Eq, PartialOrd, Ord)]
pub struct AppliedDeparture {
    /// The file's `/`-separated path relative to the tree root.
    pub file: String,
    /// Where in the file it applies.
    pub location: Location,
    /// The catalog entry's id.
    pub id: String,
}

/// Where an [`AppliedDeparture`] applies.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
pub enum Location {
    /// A whole file only one side has, which a file rule accounts for.
    WholeFile,
    /// crozier's 1-based line where it starts.
    Line(NonZeroUsize),
}

impl Location {
    /// The location as the departure ledger and the compare report write it:
    /// the 1-based line, or 0 for a whole file.
    #[must_use]
    pub fn as_number(self) -> usize {
        match self {
            Location::WholeFile => 0,
            Location::Line(line) => line.get(),
        }
    }
}

/// The comparison of two whole trees.
#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct TreeComparison {
    /// Every differing path (sorted) with how it differs. Empty is a match.
    pub differences: Vec<(String, Difference)>,
    /// Every departure applied, sorted by file, line and id — in files that
    /// still differ too.
    pub departures: Vec<AppliedDeparture>,
}

/// Compare the whole `reference_root` tree with the whole `crozier_root` tree
/// under the engine, returning every differing path with how it differs and
/// every departure applied. `file_filter` keeps only paths containing it;
/// `include_text_diffs` attaches each text difference's unified diff.
///
/// # Errors
///
/// When either walk fails (a symbolic link, an unreadable directory), or when
/// the reference holds no files and no filter was given — an empty reference
/// never counts as a match.
pub fn compare_trees(
    reference_root: &Path,
    crozier_root: &Path,
    file_filter: Option<&str>,
    include_text_diffs: bool,
) -> Result<TreeComparison, String> {
    compare_trees_with_document(
        reference_root,
        crozier_root,
        file_filter,
        include_text_diffs,
        None,
    )
}

/// Compare complete trees with optional parsed source constraints for example
/// defects whose constraints do not survive in emitted Python.
///
/// # Errors
///
/// Reports the same filesystem and empty-reference errors as [`compare_trees`].
pub fn compare_trees_with_document(
    reference_root: &Path,
    crozier_root: &Path,
    file_filter: Option<&str>,
    include_text_diffs: bool,
    source: Option<crate::openapi::OpenApi>,
) -> Result<TreeComparison, String> {
    let reference_files: BTreeSet<String> = walk_files(reference_root)?.into_iter().collect();
    if reference_files.is_empty() && file_filter.is_none() {
        return Err(format!(
            "no reference files under {} — the tree walk is broken",
            reference_root.display()
        ));
    }
    let crozier_files: BTreeSet<String> = walk_files(crozier_root)?.into_iter().collect();
    let context = match source {
        Some(source) => {
            Context::from_trees(reference_root, crozier_root).with_source_document(source)
        }
        None => Context::from_trees(reference_root, crozier_root),
    };
    let paths: BTreeSet<&String> = reference_files.union(&crozier_files).collect();
    let mut comparison = TreeComparison::default();

    for rel in paths {
        if file_filter.is_some_and(|filter| !rel.contains(filter)) {
            continue;
        }
        let only = match (reference_files.contains(rel), crozier_files.contains(rel)) {
            (true, false) => Some((Side::Reference, Difference::OnlyInReference)),
            (false, true) => Some((Side::Crozier, Difference::OnlyInCrozier)),
            _ => None,
        };
        let difference = match only {
            Some((side, difference)) => match file_departure(&context, rel, side) {
                Some(id) => {
                    comparison.departures.push(AppliedDeparture {
                        file: rel.clone(),
                        location: Location::WholeFile,
                        id: id.to_string(),
                    });
                    None
                }
                None => Some(difference),
            },
            _ => {
                let (difference, departures) = file_difference(
                    &context,
                    rel,
                    &reference_root.join(rel),
                    &crozier_root.join(rel),
                    include_text_diffs,
                );
                comparison
                    .departures
                    .extend(departures.into_iter().map(|departure| AppliedDeparture {
                        file: rel.clone(),
                        location: Location::Line(departure.line),
                        id: departure.id.to_string(),
                    }));
                difference
            }
        };
        if let Some(difference) = difference {
            comparison.differences.push((rel.clone(), difference));
        }
    }
    Ok(comparison)
}

/// How the file present on both sides at `rel` differs, if at all, and the
/// departures applied in it.
fn file_difference(
    context: &Context,
    rel: &str,
    reference_path: &Path,
    crozier_path: &Path,
    include_text_diffs: bool,
) -> (Option<Difference>, Vec<FileDeparture>) {
    let processing = |message: String| (Some(Difference::Processing(message)), Vec::new());
    let reference = match std::fs::read(reference_path) {
        Ok(content) => content,
        Err(error) => return processing(format!("could not read the reference file: {error}")),
    };
    let crozier = match std::fs::read(crozier_path) {
        Ok(content) => content,
        Err(error) => return processing(format!("could not read crozier's file: {error}")),
    };
    if reference == crozier {
        return (None, Vec::new());
    }
    let (Ok(reference_text), Ok(crozier_text)) = (
        std::str::from_utf8(&reference),
        std::str::from_utf8(&crozier),
    ) else {
        return (
            Some(Difference::Binary {
                reference: reference.len(),
                crozier: crozier.len(),
            }),
            Vec::new(),
        );
    };
    match compare_file_with_origins(context, rel, crozier_text, reference_text) {
        Ok(compared) => {
            let difference = (!compared.comparison.matches()).then(|| {
                Difference::Text(include_text_diffs.then(|| compared.diff().unwrap_or_default()))
            });
            (difference, compared.comparison.departures)
        }
        Err(error) => processing(error),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn write(root: &Path, rel: &str, content: &[u8]) {
        let path = root.join(rel);
        std::fs::create_dir_all(path.parent().unwrap()).unwrap();
        std::fs::write(path, content).unwrap();
    }

    fn compare(rel: &str, crozier: &str, reference: &str) -> FileComparison {
        compare_file(&Context::default(), rel, crozier, reference).unwrap()
    }

    fn ids(compared: &FileComparison) -> Vec<(usize, &'static str)> {
        compared
            .departures
            .iter()
            .map(|departure| (departure.line.get(), departure.id))
            .collect()
    }

    fn exact_test_region(
        pair: &Pair<'_>,
        before: &[&str],
        after: &[&str],
    ) -> Option<departures::Region> {
        let start = pair
            .crozier
            .windows(before.len())
            .position(|lines| lines == before)?;
        let target = pair
            .fern
            .windows(after.len())
            .position(|lines| lines == after)?;
        Some(departures::Region {
            crozier: start..start + before.len(),
            fern: target..target + after.len(),
        })
    }

    fn union_test_region(pair: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        Ok(exact_test_region(
            pair,
            &["    kind=ChoiceWindow(", "        lookback=20,", "    ),"],
            &["    kind=ChoiceZero.NORTH,"],
        ))
    }

    fn file_test_region(pair: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        Ok(exact_test_region(
            pair,
            &["client.upload(", "    file=\"example_file\",", ")"],
            &["client.upload()"],
        ))
    }

    #[test]
    fn independent_regions_compose_and_report_unexplained_original_lines() {
        let fern = "start\n    kind=ChoiceZero.NORTH,\nmiddle\nclient.upload()\nend";
        let crozier = "start\n    kind=ChoiceWindow(\n        lookback=20,\n    ),\nmiddle\nclient.upload(\n    file=\"example_file\",\n)\nend";
        let rules: &[(&str, departures::RegionRule)] =
            &[("union", union_test_region), ("file", file_test_region)];
        let compared =
            compare_file_using_regions(&Context::default(), "client.py", crozier, fern, rules)
                .unwrap();
        assert!(compared.comparison.matches());
        assert_eq!(ids(&compared.comparison), [(2, "union"), (6, "file")]);
        let changed = crozier.replace("\nend", "\nunexplained");
        let compared =
            compare_file_using_regions(&Context::default(), "client.py", &changed, fern, rules)
                .unwrap();
        assert!(!compared.comparison.matches());
        let diff = compared.diff().unwrap();
        assert!(diff.contains("unexplained"), "{diff}");
        assert!(diff.contains("original crozier line(s): 9"), "{diff}");
        for (id, rule) in rules {
            let a = if *id == "union" {
                "    kind=ChoiceZero.NORTH,"
            } else {
                "client.upload()"
            };
            let b = if *id == "union" {
                "    kind=ChoiceWindow(\n        lookback=20,\n    ),"
            } else {
                "client.upload(\n    file=\"example_file\",\n)"
            };
            let compared =
                compare_file_using_regions(&Context::default(), "client.py", b, a, &[(*id, *rule)])
                    .unwrap();
            assert!(compared.comparison.matches());
            assert_eq!(ids(&compared.comparison), [(1, *id)]);
        }
    }

    fn insertion_test_region(pair: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        let Some(start) = pair.crozier.iter().position(|line| *line == "end") else {
            return Ok(None);
        };
        let Some(target) = pair.fern.iter().position(|line| *line == "header") else {
            return Ok(None);
        };
        Ok(Some(departures::Region {
            crozier: start..start,
            fern: target..target + 1,
        }))
    }

    #[test]
    fn reference_only_insertions_keep_the_original_anchor() {
        for (crozier, fern, expected, rules) in [
            (
                "start\nend",
                "start\nheader\nend",
                2,
                vec![("insert", insertion_test_region as departures::RegionRule)],
            ),
            (
                "client.upload(\n    file=\"example_file\",\n)\nend",
                "client.upload()\nheader\nend",
                4,
                vec![
                    ("file", file_test_region as departures::RegionRule),
                    ("insert", insertion_test_region),
                ],
            ),
        ] {
            let compared =
                compare_file_using_regions(&Context::default(), "client.py", crozier, fern, &rules)
                    .unwrap();
            assert!(compared.comparison.matches());
            assert!(
                ids(&compared.comparison).contains(&(expected, "insert")),
                "{:?}",
                ids(&compared.comparison)
            );
        }
    }

    fn broad_file_test_region(pair: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        let generated = pair.crozier.join("\n").replace(
            "client.upload(\n    file=\"example_file\",\n)",
            "client.upload()",
        );
        if generated == pair.fern.join("\n") && pair.crozier != pair.fern {
            Ok(Some(departures::Region {
                fern: 0..pair.fern.len(),
                crozier: 0..pair.crozier.len(),
            }))
        } else {
            Ok(None)
        }
    }

    #[test]
    fn disjoint_changes_compose_inside_overlapping_verification_scopes() {
        let fern = "start\n    kind=ChoiceZero.NORTH,\nlabel=\"glassware\"\nclient.upload()\nend";
        let crozier = "start\n    kind=ChoiceWindow(\n        lookback=20,\n    ),\nlabel=\"glassware\"\nclient.upload(\n    file=\"example_file\",\n)\nend";
        let rules: &[(&str, departures::RegionRule)] = &[
            ("union", union_test_region),
            ("file", broad_file_test_region),
        ];
        let compared =
            compare_file_using_regions(&Context::default(), "client.py", crozier, fern, rules)
                .unwrap();
        assert!(compared.comparison.matches());
        assert_eq!(ids(&compared.comparison), [(1, "file"), (2, "union")]);
        let changed = crozier.replace("label=\"glassware\"", "label=\"unexplained\"");
        let compared =
            compare_file_using_regions(&Context::default(), "client.py", &changed, fern, rules)
                .unwrap();
        let diff = compared.diff().unwrap();
        assert!(diff.contains("unexplained"), "{diff}");
        assert!(
            compared
                .unexplained_original_lines
                .contains(&NonZeroUsize::new(5).unwrap()),
            "{diff}"
        );
    }

    fn overlapping_test_region(pair: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        if pair.crozier.contains(&"    kind=ChoiceZero.NORTH,") {
            Ok(Some(departures::Region {
                fern: 0..1,
                crozier: 0..2,
            }))
        } else {
            Ok(None)
        }
    }

    fn non_progressing_test_region(_: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        Ok(Some(departures::Region {
            fern: 0..1,
            crozier: 0..1,
        }))
    }

    #[test]
    fn overlapping_and_non_progressing_regions_are_refused() {
        let fern = "start\n    kind=ChoiceZero.NORTH,\nend";
        let crozier = "start\n    kind=ChoiceWindow(\n        lookback=20,\n    ),\nunexplained";
        let error = compare_file_using_regions(
            &Context::default(),
            "client.py",
            crozier,
            fern,
            &[
                ("union", union_test_region),
                ("overlap", overlapping_test_region),
            ],
        )
        .unwrap_err();
        assert!(error.contains("overlapping"), "{error}");
        let error = compare_file_using_regions(
            &Context::default(),
            "client.py",
            crozier,
            fern,
            &[("stuck", non_progressing_test_region)],
        )
        .unwrap_err();
        assert!(error.contains("non-progressing"), "{error}");
    }

    fn invalid_crozier_region(_: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        Ok(Some(departures::Region {
            fern: 0..1,
            crozier: 0..usize::MAX,
        }))
    }

    fn invalid_reference_region(_: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        Ok(Some(departures::Region {
            fern: 0..usize::MAX,
            crozier: 0..1,
        }))
    }

    #[test]
    fn invalid_callback_ranges_are_refused_by_the_comparison_engine() {
        for (name, rule, expected) in [
            (
                "crozier",
                invalid_crozier_region as departures::RegionRule,
                "invalid crozier region",
            ),
            (
                "reference",
                invalid_reference_region as departures::RegionRule,
                "invalid reference region",
            ),
        ] {
            let error = compare_file_using_regions(
                &Context::default(),
                "client.py",
                "old",
                "new",
                &[(name, rule)],
            )
            .unwrap_err();
            assert!(error.contains(expected), "{error}");
        }
    }

    /// Accounts for crozier's `x` against Fern's `X`, the first region of the pair.
    fn first_line_edit(pair: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        Ok(
            (pair.crozier.get(1) == Some(&"x")).then_some(departures::Region {
                fern: 1..2,
                crozier: 1..2,
            }),
        )
    }

    /// Reads the pair's alignment on every pass, and once the first region is
    /// accounted for claims the first difference it shows: only an alignment of
    /// the lines as they stand after that edit names the second one.
    fn aligned_difference(pair: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        let ops = pair.alignment();
        if pair.crozier.get(1) == Some(&"x") {
            return Ok(None);
        }
        let deleted = ops.iter().find_map(|op| match op {
            Op::Delete(line) => Some(*line),
            _ => None,
        });
        let inserted = ops.iter().find_map(|op| match op {
            Op::Insert(line) => Some(*line),
            _ => None,
        });
        Ok(deleted
            .zip(inserted)
            .map(|(fern, crozier)| departures::Region {
                fern: fern..fern + 1,
                crozier: crozier..crozier + 1,
            }))
    }

    /// A value the engine keeps across its passes over one pair must follow the
    /// edits the passes make: after `first_line_edit` rewrites line 1, the
    /// alignment `aligned_difference` reads has to be of the rewritten lines.
    #[test]
    fn a_rule_after_an_applied_region_aligns_the_lines_as_they_now_stand() {
        let compared = compare_file_using_regions(
            &Context::default(),
            "client.py",
            "a\nx\nb\ny\nc\n",
            "a\nX\nb\nY\nc\n",
            &[
                (
                    "aligned-difference",
                    aligned_difference as departures::RegionRule,
                ),
                ("first-line-edit", first_line_edit as departures::RegionRule),
            ],
        )
        .expect("both regions apply");
        assert_eq!(compared.comparison.residual, None);
        let applied: Vec<(usize, &str)> = compared
            .comparison
            .departures
            .iter()
            .map(|departure| (departure.line.get(), departure.id))
            .collect();
        assert_eq!(applied, [(2, "first-line-edit"), (4, "aligned-difference")]);
    }

    static REPEAT_CALLBACK_CALLS: std::sync::atomic::AtomicUsize =
        std::sync::atomic::AtomicUsize::new(0);

    fn repeated_callback_attempt(_: &Pair<'_>) -> Result<Option<departures::Region>, String> {
        use std::sync::atomic::Ordering;
        // Bound the faulty callback so the test still terminates if both defensive
        // refusal guards are deliberately removed to verify the regression.
        if REPEAT_CALLBACK_CALLS.fetch_add(1, Ordering::SeqCst) >= 4 {
            return Ok(None);
        }
        Ok(Some(departures::Region {
            fern: 0..1,
            crozier: 0..1,
        }))
    }

    #[test]
    fn repeated_callback_attempt_is_refused_by_the_comparison_engine() {
        use std::sync::atomic::Ordering;
        REPEAT_CALLBACK_CALLS.store(0, Ordering::SeqCst);
        let error = compare_file_using_regions(
            &Context::default(),
            "client.py",
            "old\nother",
            "new\nunexplained",
            &[("repeat", repeated_callback_attempt)],
        )
        .unwrap_err();
        assert!(
            error.contains("non-progressing")
                || error.contains("repeated")
                || error.contains("overlapping"),
            "{error}"
        );
        assert!(REPEAT_CALLBACK_CALLS.load(Ordering::SeqCst) >= 2);
    }

    const WRAPPER: &str = "src/acme/core/client_wrapper.py";

    #[test]
    fn identity_headers_are_departures_line_by_line() {
        let crozier = concat!(
            "# crozier\nh = {\n    \"X-Crozier-Language\": \"Python\",\n    ",
            "\"X-Crozier-SDK-Name\": \"x\",\n    \"X-Crozier-SDK-Version\": \"0.0.0\",\n}\n"
        );
        let reference = concat!(
            "\nh = {\n    \"X-Fern-Language\": \"Python\",\n    ",
            "\"X-Fern-SDK-Name\": \"x\",\n    \"X-Fern-SDK-Version\": \"0.0.0\",\n}\n"
        );
        // crozier's tree names its project `x`, which its SDK-Name line carries.
        let context = Context::from_sources([], [("pyproject.toml", "name = \"x\"\n")]);
        let compare = |rel: &str, crozier: &str, reference: &str| {
            compare_file(&context, rel, crozier, reference).unwrap()
        };
        let compared = compare(WRAPPER, crozier, reference);
        assert!(compared.matches(), "{:?}", compared.diff());
        assert_eq!(
            ids(&compared),
            [
                (3, "sdk-identity-header-prefix"),
                (4, "sdk-identity-header-prefix"),
                (5, "sdk-identity-header-prefix"),
            ]
        );
        // A reference with no SDK pair, or another published version: the pair
        // is crozier's packaging.
        let unpackaged = "\nh = {\n    \"X-Fern-Language\": \"Python\",\n}\n";
        let compared = compare(WRAPPER, crozier, unpackaged);
        assert!(compared.matches(), "{:?}", compared.diff());
        assert_eq!(
            ids(&compared),
            [
                (3, "sdk-identity-header-prefix"),
                (4, "sdk-name-version-headers"),
                (5, "sdk-name-version-headers"),
            ]
        );
        let released = reference.replace("\"0.0.0\"", "\"2.3.1\"");
        let compared = compare(WRAPPER, crozier, &released);
        assert!(compared.matches(), "{:?}", compared.diff());
        assert_eq!(
            ids(&compared),
            [
                (3, "sdk-identity-header-prefix"),
                (4, "sdk-identity-header-prefix"),
                (5, "sdk-name-version-headers"),
            ]
        );
        // A crozier version other than its fixed one is no departure: the line
        // fails, naming it.
        let wrong = crozier.replace("\"0.0.0\"", "\"9.9.9\"");
        let compared = compare(WRAPPER, &wrong, &released);
        assert!(!compared.matches());
        assert!(
            compared
                .diff()
                .unwrap()
                .contains("+     \"X-Crozier-SDK-Version\": \"9.9.9\","),
            "{:?}",
            compared.diff()
        );
        assert!(!compare(WRAPPER, &wrong, unpackaged).matches());
    }

    #[test]
    fn a_difference_no_rule_explains_still_fails_beside_a_departure() {
        let crozier = "h = {\n    \"X-Crozier-Language\": \"Python\",\n}\nx = 1\n";
        // On the same line as the departure.
        let same_line = "h = {\n    \"X-Fern-Language\": \"Pythn\",\n}\nx = 1\n";
        let compared = compare(WRAPPER, crozier, same_line);
        assert!(!compared.matches());
        assert!(compared.departures.is_empty());
        let diff = compared.diff().unwrap();
        assert!(
            diff.contains("-     \"X-Fern-Language\": \"Pythn\","),
            "{diff}"
        );
        // Elsewhere in the same file: the departure applies, the rest fails.
        let elsewhere = "h = {\n    \"X-Fern-Language\": \"Python\",\n}\nx = 2\n";
        let compared = compare(WRAPPER, crozier, elsewhere);
        assert!(!compared.matches());
        assert_eq!(ids(&compared), [(2, "sdk-identity-header-prefix")]);
        let diff = compared.diff().unwrap();
        assert!(
            diff.contains("- x = 2") && diff.contains("+ x = 1"),
            "{diff}"
        );
        assert!(!diff.contains("X-Crozier"), "{diff}");
        // The header rule holds only in the client wrapper.
        let compared = compare(
            "src/acme/client.py",
            crozier,
            &crozier.replace("X-Crozier-", "X-Fern-"),
        );
        assert!(!compared.matches() && compared.departures.is_empty());
    }

    #[test]
    fn comments_and_init_leading_blank_lines_are_mechanics_not_departures() {
        let compared = compare("a/b.py", "x = 1  # crozier\n", "x = 1  # reference\n");
        assert!(compared.matches() && compared.departures.is_empty());
        let compared = compare(
            "pkg/__init__.py",
            "# header\nimport a\n",
            "# other header\n\n# isort: skip_file\n\nimport a\n",
        );
        assert!(compared.matches() && compared.departures.is_empty());
        // Only `__init__.py` drops them, and only leading ones.
        assert!(!compare("pkg/client.py", "# h\nimport a\n", "\n\nimport a\n").matches());
        assert!(!compare("__init__.py", "import a\n\nx\n", "import a\nx\n").matches());
        assert!(compare("__init__.py", "\n", "").matches());
        // Other files are compared as written, comments included.
        assert!(!compare("README.md", "# Title\n", "# Other\n").matches());
    }

    #[test]
    fn init_import_order_is_one_departure_at_crozier_s_first_moved_line() {
        let crozier = concat!(
            "# crozier\nimport typing\n\nif typing.TYPE_CHECKING:\n    from .a import A\n    ",
            "from .b import B\n    from .c import C\n_dynamic_imports = {}\n"
        );
        let reference = concat!(
            "\n\n\nimport typing\n\nif typing.TYPE_CHECKING:\n    from .b import B\n    ",
            "from .a import A\n    from .c import C\n_dynamic_imports = {}\n"
        );
        let compared = compare("src/acme/types/__init__.py", crozier, reference);
        assert!(compared.matches(), "{:?}", compared.diff());
        assert_eq!(ids(&compared), [(5, "init-type-checking-import-order")]);
        // The root package's block is written in Fern's order, so a reordering
        // there is a difference (#920).
        for root in ["src/acme/__init__.py", "__init__.py"] {
            let compared = compare(root, crozier, reference);
            assert!(
                !compared.matches() && compared.departures.is_empty(),
                "{root}"
            );
        }
        // Another difference outside the block still fails.
        let other = reference.replace("_dynamic_imports = {}", "_dynamic_imports = {1: 2}");
        let compared = compare("src/acme/types/__init__.py", crozier, &other);
        assert!(!compared.matches());
        // A block importing something else is no reordering.
        let other = reference.replace("from .c import C", "from .c import D");
        let compared = compare("src/acme/types/__init__.py", crozier, &other);
        assert!(!compared.matches() && compared.departures.is_empty());
    }

    #[test]
    fn init_import_order_admits_reordered_statements_beside_another_difference() {
        // A subpackage's block whose statements the two sides order
        // differently (the root package's is written in Fern's order, #920).
        // The `.types` statement also differs by a name, which no rule
        // explains.
        let block = |types: &str, order: [&str; 4]| {
            format!(
                "import typing\n\nif typing.TYPE_CHECKING:\n    from .types import {types}\n{}_dynamic_imports = {{}}\n",
                order.iter().map(|line| format!("    {line}\n")).collect::<String>()
            )
        };
        let (auth, client, environment, user) = (
            "from .auth import (\n        AuthMeResponse,\n    )",
            "from .client import AsyncFernApi, FernApi",
            "from .environment import FernApiEnvironment",
            "from .user import UserIndexResponse",
        );
        let crozier = block("Account", [client, environment, auth, user]);
        let reference = block("Account", [auth, client, environment, user]);
        let compared = compare("src/fern/types/__init__.py", &crozier, &reference);
        assert!(compared.matches(), "{:?}", compared.diff());
        assert_eq!(ids(&compared), [(5, "init-type-checking-import-order")]);

        let reference = block("Account, ErrorBody", [auth, client, environment, user]);
        let compared = compare("src/fern/types/__init__.py", &crozier, &reference);
        assert!(!compared.matches());
        assert_eq!(ids(&compared), [(5, "init-type-checking-import-order")]);
        let diff = compared.diff().expect("the name difference remains");
        assert!(
            diff.contains("ErrorBody") && !diff.contains("from .client"),
            "{diff}"
        );

        // A moved statement importing another name is no reordering.
        let moved = auth.replace("AuthMeResponse", "AuthMeResponse,\n        AuthToken");
        let reference = block("Account, ErrorBody", [&moved, client, environment, user]);
        let compared = compare("src/fern/types/__init__.py", &crozier, &reference);
        assert!(!compared.matches() && compared.departures.is_empty());
        // Nor is a tag subpackage's statement moving among the others.
        let reference = block("Account, ErrorBody", [user, client, environment, auth]);
        let compared = compare("src/fern/types/__init__.py", &crozier, &reference);
        assert!(!compared.matches() && compared.departures.is_empty());
        // Nor is one importing from a module only one side has.
        let reference = block(
            "Account, ErrorBody",
            [auth, client, "from .zone import Zone", user],
        );
        let compared = compare("src/fern/types/__init__.py", &crozier, &reference);
        assert!(!compared.matches() && compared.departures.is_empty());
    }

    #[test]
    fn metadata_generator_config_is_one_departure_on_that_path_only() {
        let crozier = crate::emit::FERN_METADATA_RECORD;
        let reference = crozier.replace("python_enums", "literals");
        let compared = compare(FERN_METADATA, crozier, &reference);
        assert!(compared.matches(), "{:?}", compared.diff());
        assert_eq!(ids(&compared), [(7, "fern-metadata-generator-config")]);
        let start = crozier.find("  \"generatorConfig\"").unwrap();
        let end = crozier.find("  \"invokedBy\"").unwrap();
        let absent = format!("{}{}", &crozier[..start], &crozier[end..]);
        let compared = compare(FERN_METADATA, crozier, &absent);
        assert!(compared.matches(), "{:?}", compared.diff());
        assert_eq!(ids(&compared), [(5, "fern-metadata-generator-config")]);
        // crozier's own member changed is no departure: the file fails.
        let wrong = crozier.replace("python_enums", "literals");
        let compared = compare(FERN_METADATA, &wrong, &absent);
        assert!(!compared.matches() && compared.departures.is_empty());
        // Any other `…metadata.json` is SDK content, compared as written.
        for rel in [
            "types/user_metadata.json",
            "foo/metadata.json",
            "metadata.json",
            "foo/.fern/metadata.json",
        ] {
            let compared = compare(rel, crozier, &reference);
            assert!(
                !compared.matches() && compared.departures.is_empty(),
                "{rel}"
            );
        }
    }

    /// crozier's own side of the packaging and metadata departures, changed.
    /// `crozier compare` always compares crozier's untouched output, so this
    /// generates the `client-class-name` fixture in process and edits the tree
    /// on disk: a version other than crozier's fixed one, or a `generatorConfig`
    /// other than its fixed record's, is no departure, and the comparison names
    /// the file.
    #[test]
    fn crozier_s_own_sdk_version_or_metadata_record_changed_is_no_departure() {
        let (wrapper, metadata) = ("src/fern/core/client_wrapper.py", FERN_METADATA);
        let fixture =
            Path::new(env!("CARGO_MANIFEST_DIR")).join("tests/fixtures/client-class-name");
        let out = tempfile::tempdir().unwrap();
        crate::generate(crate::GenerateArgs {
            spec: fixture.join("openapi.yml"),
            output: out.path().to_path_buf(),
            package_name: Some("fern".into()),
            project_name: Some("default_package_name".into()),
            client_class_name: Some("AcmeClient".into()),
            audiences: Vec::new(),
            audience_strict: false,
            fern_strict: false,
            extra_fields: crate::settings::ExtraFields::Allow,
            enum_type: crate::settings::EnumType::PythonEnums,
            default_max_retries: crate::settings::DEFAULT_MAX_RETRIES,
            layout: crate::settings::Layout::Packaged,
        })
        .unwrap();
        let reference = tempfile::tempdir().unwrap();
        for rel in walk_files(&fixture.join("expected")).unwrap() {
            let text = std::fs::read(fixture.join("expected").join(&rel)).unwrap();
            write(reference.path(), &rel, &text);
        }
        // A reference released as 2.3.1: crozier's 0.0.0 is the departure.
        let edit = |root: &Path, rel: &str, from: &str, to: &str| {
            let text = std::fs::read_to_string(root.join(rel)).unwrap();
            assert!(text.contains(from), "{rel} holds no {from:?}");
            std::fs::write(root.join(rel), text.replacen(from, to, 1)).unwrap();
        };
        edit(
            reference.path(),
            wrapper,
            "\"X-Fern-SDK-Version\": \"0.0.0\"",
            "\"X-Fern-SDK-Version\": \"2.3.1\"",
        );
        let compare = || compare_trees(reference.path(), out.path(), None, true).unwrap();
        let differing = |compared: &TreeComparison| -> Vec<String> {
            compared
                .differences
                .iter()
                .map(|(rel, _)| rel.clone())
                .collect()
        };
        let applied = |compared: &TreeComparison, id: &str, file: &str| {
            compared
                .departures
                .iter()
                .any(|departure| departure.id == id && departure.file == file)
        };
        let compared = compare();
        assert!(compared.differences.is_empty(), "{compared:?}");
        assert!(applied(&compared, "sdk-name-version-headers", wrapper));
        assert!(applied(
            &compared,
            "fern-metadata-generator-config",
            metadata
        ));

        edit(
            out.path(),
            wrapper,
            "\"X-Crozier-SDK-Version\": \"0.0.0\"",
            "\"X-Crozier-SDK-Version\": \"9.9.9\"",
        );
        let compared = compare();
        assert_eq!(differing(&compared), [wrapper]);
        assert!(!applied(&compared, "sdk-name-version-headers", wrapper));

        edit(out.path(), wrapper, "\"9.9.9\"", "\"0.0.0\"");
        edit(out.path(), metadata, "\"python_enums\"", "\"literals\"");
        let compared = compare();
        assert_eq!(differing(&compared), [metadata]);
        assert!(!applied(
            &compared,
            "fern-metadata-generator-config",
            metadata
        ));
    }

    #[test]
    fn readme_casing_needs_the_trees_classes() {
        let crozier = "# Acme\n\nfrom LanternHarbor import AsyncLanternHarborApi\n";
        let reference = "# Acme\n\nfrom LanternHarbor import AsyncLanternharborApi\n";
        // Compared alone, nothing says which class the code defines.
        assert!(!compare("README.md", crozier, reference).matches());
        let context = Context::from_sources(
            [("client.py", "class AsyncLanternHarborApi:\n")],
            [("client.py", "class AsyncLanternHarborApi:\n")],
        );
        let compared = compare_file(&context, "README.md", crozier, reference).unwrap();
        assert!(compared.matches(), "{:?}", compared.diff());
        assert_eq!(ids(&compared), [(3, "readme-client-class-casing")]);
    }

    #[test]
    fn a_rule_that_cannot_run_is_an_error() {
        let error = compare_file(
            &Context::default(),
            "types/__init__.py",
            "if typing.TYPE_CHECKING:\n    def (:\n    import b\nx\n",
            "if typing.TYPE_CHECKING:\n    import b\n    def (:\nx\n",
        )
        .unwrap_err();
        assert!(error.contains("ruff isort failed"), "{error}");
    }

    #[test]
    fn alignment_pairs_the_longest_common_run() {
        let a = ["a", "b", "c", "d"];
        let b = ["a", "x", "c", "d", "e"];
        let ops = align(a.len(), b.len(), |i, j| a[i] == b[j]);
        assert_eq!(
            ops,
            [
                Op::Equal(0, 0),
                Op::Delete(1),
                Op::Insert(1),
                Op::Equal(2, 2),
                Op::Equal(3, 3),
                Op::Insert(4),
            ]
        );
        assert_eq!(align(0, 1, |_, _| true), [Op::Insert(0)]);
        assert_eq!(align(1, 0, |_, _| true), [Op::Delete(0)]);
        let (a, b) = (["x", "a", "y"], ["a", "x"]);
        assert_eq!(
            align(a.len(), b.len(), |i, j| a[i] == b[j]),
            [Op::Delete(0), Op::Equal(1, 0), Op::Delete(2), Op::Insert(1)]
        );
    }

    #[test]
    fn unified_diff_reports_only_real_changes() {
        assert_eq!(unified_diff("a\nb\nc", "a\nb\nc"), None);
        let d = unified_diff("a\nb\nc", "a\nB\nc").expect("differs");
        assert!(d.contains("- b") && d.contains("+ B"), "{d}");
        assert!(d.contains("  a") && d.contains("  c"), "{d}");
        // Trailing additions and removals both surface.
        let d = unified_diff("a", "a\nb").unwrap();
        assert!(d.contains("+ b"), "{d}");
        let d = unified_diff("a\nb", "a").unwrap();
        assert!(d.contains("- b"), "{d}");

        let big = (0..40).map(|n| n.to_string()).collect::<Vec<_>>();
        let mut changed = big.clone();
        changed[0] = "first".into();
        changed[39] = "last".into();
        let d = unified_diff(&big.join("\n"), &changed.join("\n")).unwrap();
        assert!(d.contains("unchanged line(s)"), "{d}");
        assert!(!d.contains("\n  20\n"), "{d}");
        let mut head_only = big.clone();
        head_only[0] = "first".into();
        let d = unified_diff(&big.join("\n"), &head_only.join("\n")).unwrap();
        assert!(d.ends_with("unchanged line(s))\n"), "{d}");
    }

    /// A file only one side has is no difference where a file rule accounts
    /// for it: Fern's empty-namespace package over the root, crozier's under
    /// `_/`, report the departure at line 0 for each moved file and at line 1
    /// for the root files replaced whole — and a moved file that is not Fern's
    /// copy stays a difference.
    #[test]
    fn compare_trees_accounts_for_moved_files_under_a_file_rule() {
        let reference = tempfile::tempdir().unwrap();
        let crozier = tempfile::tempdir().unwrap();
        let (r, c) = (reference.path(), crozier.path());
        let raw = b"from ..core.client_wrapper import SyncClientWrapper\n\n\nclass RawClient:\n    pass\n";
        write(
            r,
            "src/fern/client.py",
            b"from ..core.client_wrapper import SyncClientWrapper\n\n\nclass Client:\n    pass\n",
        );
        write(r, "src/fern/raw_client.py", raw);
        write(r, "src/fern/__init__.py", b"\n");
        write(c, "src/fern/client.py", b"class FernApi:\n    pass\n");
        write(c, "src/fern/__init__.py", b"from .client import FernApi\n");
        write(
            c,
            "src/fern/_/client.py",
            b"from ..core.client_wrapper import SyncClientWrapper\n\n\nclass Client:\n    pass\n",
        );
        write(c, "src/fern/_/raw_client.py", raw);
        write(c, "src/fern/_/__init__.py", b"\n");

        let found = compare_trees(r, c, None, false).unwrap();
        assert!(found.differences.is_empty(), "{found:?}");
        let applied: Vec<(&str, usize)> = found
            .departures
            .iter()
            .map(|departure| {
                assert_eq!(departure.id, "empty-namespace-package");
                (departure.file.as_str(), departure.location.as_number())
            })
            .collect();
        assert_eq!(
            applied,
            [
                ("src/fern/_/__init__.py", 0),
                ("src/fern/_/client.py", 0),
                ("src/fern/_/raw_client.py", 0),
                ("src/fern/__init__.py", 1),
                ("src/fern/client.py", 1),
                ("src/fern/raw_client.py", 0),
            ]
        );

        write(c, "src/fern/_/raw_client.py", b"class Other:\n    pass\n");
        let found = compare_trees(r, c, None, false).unwrap();
        assert!(found.departures.is_empty(), "{found:?}");
        assert!(found.differences.contains(&(
            "src/fern/raw_client.py".to_string(),
            Difference::OnlyInReference
        )));
    }

    #[test]
    fn compare_trees_is_bidirectional_skips_provenance_and_reports_departures() {
        let reference = tempfile::tempdir().unwrap();
        let crozier = tempfile::tempdir().unwrap();
        let (r, c) = (reference.path(), crozier.path());
        write(r, "same.py", b"x = 1  # a\n");
        write(c, "same.py", b"x = 1  # b\n");
        write(r, "changed.txt", b"reference\n");
        write(c, "changed.txt", b"crozier\n");
        write(r, "dir/only-reference.txt", b"r\n");
        write(c, "only-crozier.txt", b"c\n");
        write(r, "bin.dat", &[0xff, 0x00]);
        write(c, "bin.dat", &[0xfe]);
        write(r, "identical.bin", &[0xff]);
        write(c, "identical.bin", &[0xff]);
        write(r, PROVENANCE_FILE, b"{}");
        write(
            r,
            "core/client_wrapper.py",
            b"h = {\n    \"X-Fern-Language\": \"Python\",\n}\n",
        );
        write(
            c,
            "core/client_wrapper.py",
            b"h = {\n    \"X-Crozier-Language\": \"Python\",\n}\n",
        );

        let found = compare_trees(r, c, None, true).unwrap();
        let paths: Vec<&str> = found.differences.iter().map(|(p, _)| p.as_str()).collect();
        assert_eq!(
            paths,
            [
                "bin.dat",
                "changed.txt",
                "dir/only-reference.txt",
                "only-crozier.txt"
            ]
        );
        assert_eq!(
            found.differences[0].1,
            Difference::Binary {
                reference: 2,
                crozier: 1
            }
        );
        let Difference::Text(Some(diff)) = &found.differences[1].1 else {
            panic!("{found:?}");
        };
        assert!(diff.contains("- reference") && diff.contains("+ crozier"));
        assert_eq!(found.differences[2].1, Difference::OnlyInReference);
        assert_eq!(found.differences[3].1, Difference::OnlyInCrozier);
        assert_eq!(
            found.departures,
            [AppliedDeparture {
                file: "core/client_wrapper.py".into(),
                location: Location::Line(NonZeroUsize::new(2).unwrap()),
                id: "sdk-identity-header-prefix".into(),
            }]
        );

        let summary = compare_trees(r, c, Some("changed"), false).unwrap();
        assert_eq!(
            summary.differences,
            [("changed.txt".to_string(), Difference::Text(None))]
        );
        assert!(summary.departures.is_empty());
    }

    #[test]
    fn compare_trees_reads_each_tree_s_classes_for_the_casing_rule() {
        let reference = tempfile::tempdir().unwrap();
        let crozier = tempfile::tempdir().unwrap();
        let (r, c) = (reference.path(), crozier.path());
        for root in [r, c] {
            write(root, "client.py", b"class LanternHarborApi:\n    pass\n");
        }
        write(
            r,
            "README.md",
            b"from LanternHarbor import LanternharborApi\n",
        );
        write(
            c,
            "README.md",
            b"from LanternHarbor import LanternHarborApi\n",
        );
        let found = compare_trees(r, c, None, true).unwrap();
        assert!(found.differences.is_empty(), "{found:?}");
        assert_eq!(
            found.departures,
            [AppliedDeparture {
                file: "README.md".into(),
                location: Location::Line(NonZeroUsize::MIN),
                id: "readme-client-class-casing".into(),
            }]
        );
    }

    #[test]
    fn compare_trees_reports_a_pair_a_rule_cannot_run_on() {
        let reference = tempfile::tempdir().unwrap();
        let crozier = tempfile::tempdir().unwrap();
        write(
            reference.path(),
            "types/__init__.py",
            b"if typing.TYPE_CHECKING:\n    import b\n    def (:\nx\n",
        );
        write(
            crozier.path(),
            "types/__init__.py",
            b"if typing.TYPE_CHECKING:\n    def (:\n    import b\nx\n",
        );
        let found = compare_trees(reference.path(), crozier.path(), None, true).unwrap();
        assert!(
            matches!(&found.differences[0].1, Difference::Processing(e) if e.contains("ruff")),
            "{found:?}"
        );
    }

    #[test]
    fn an_empty_reference_is_never_a_match() {
        let reference = tempfile::tempdir().unwrap();
        let crozier = tempfile::tempdir().unwrap();
        let error = compare_trees(reference.path(), crozier.path(), None, true).unwrap_err();
        assert!(error.contains("no reference files"), "{error}");
        // A missing root walks as empty.
        assert!(walk_files(&reference.path().join("absent"))
            .unwrap()
            .is_empty());
    }

    #[cfg(unix)]
    #[test]
    fn symbolic_links_are_refused_not_followed() {
        use std::os::unix::fs::symlink;
        let reference = tempfile::tempdir().unwrap();
        let crozier = tempfile::tempdir().unwrap();
        let outside = tempfile::NamedTempFile::new().unwrap();
        symlink(outside.path(), reference.path().join("link")).unwrap();
        let error = compare_trees(reference.path(), crozier.path(), None, true).unwrap_err();
        assert!(
            error.contains("refusing to follow symbolic link"),
            "{error}"
        );

        let root_link = reference.path().join("root-link");
        symlink(crozier.path(), &root_link).unwrap();
        let error = walk_files(&root_link).unwrap_err();
        assert!(
            error.contains("refusing to follow symbolic link"),
            "{error}"
        );
    }

    #[cfg(unix)]
    #[test]
    fn an_unreadable_file_is_a_processing_difference() {
        use std::os::unix::fs::PermissionsExt;
        let reference = tempfile::tempdir().unwrap();
        let crozier = tempfile::tempdir().unwrap();
        write(reference.path(), "a.txt", b"a\n");
        write(crozier.path(), "a.txt", b"a\n");
        let locked = crozier.path().join("a.txt");
        std::fs::set_permissions(&locked, std::fs::Permissions::from_mode(0o000)).unwrap();
        let found = compare_trees(reference.path(), crozier.path(), None, true).unwrap();
        std::fs::set_permissions(&locked, std::fs::Permissions::from_mode(0o644)).unwrap();
        // Root can read anything; only assert when the permission bit held.
        if let Some((_, difference)) = found.differences.first() {
            assert!(
                matches!(difference, Difference::Processing(e) if e.contains("crozier's file")),
                "{found:?}"
            );
        }
        std::fs::set_permissions(
            reference.path().join("a.txt"),
            std::fs::Permissions::from_mode(0o000),
        )
        .unwrap();
        let found = compare_trees(reference.path(), crozier.path(), None, true).unwrap();
        if let Some((_, difference)) = found.differences.first() {
            assert!(
                matches!(difference, Difference::Processing(e) if e.contains("reference file")),
                "{found:?}"
            );
        }
    }

    /// A committed golden is already comment-stripped and a live reference is
    /// not; the engine strips both. That is safe for the corpus only because
    /// stripping a stripped golden changes nothing, which this pins over every
    /// committed golden and probe-measurement tree.
    #[test]
    fn stripping_a_committed_golden_again_is_a_no_op() {
        let root = Path::new(env!("CARGO_MANIFEST_DIR"));
        let mut trees = Vec::new();
        for fixture in std::fs::read_dir(root.join("tests/fixtures")).unwrap() {
            let fixture = fixture.unwrap().path();
            for golden in ["expected", "expected-flat"] {
                if fixture.join(golden).is_dir() {
                    trees.push(fixture.join(golden));
                }
            }
        }
        trees.push(root.join("docs/openapi-surface/probe-expected"));
        let mut checked = 0usize;
        let mut changed = Vec::new();
        for tree in &trees {
            for rel in walk_files(tree).unwrap() {
                if !rel.ends_with(".py") {
                    continue;
                }
                let text = std::fs::read_to_string(tree.join(&rel)).unwrap();
                if strip_python_comments(&text) != text {
                    changed.push(tree.join(&rel).display().to_string());
                }
                checked += 1;
            }
        }
        assert!(checked > 1000, "only {checked} golden modules found");
        assert!(changed.is_empty(), "stripping changed: {changed:?}");
    }

    /// A pair too large for one alignment table — 5,000 lines a side, its
    /// differences at both ends — is anchored on the lines occurring once on
    /// each side: every equal line pairs with its counterpart, and only the
    /// lines that differ are left unexplained.
    #[test]
    fn a_pair_past_the_table_bound_aligns_on_its_unique_lines() {
        let lines = 5_000;
        assert!(lines * lines > MAX_TABLE_CELLS);
        let reference: Vec<String> = (0..lines).map(|k| format!("line_{k} = {k}")).collect();
        let mut crozier = reference.clone();
        crozier[1] = "line_1 = 'changed'".to_string();
        crozier[lines - 2] = format!("line_{} = 'changed'", lines - 2);
        crozier.insert(2_500, "inserted = True".to_string());
        let compared = compare_file_with_origins(
            &Context::default(),
            "module.py",
            &crozier.join("\n"),
            &reference.join("\n"),
        )
        .unwrap();
        assert!(!compared.comparison.matches());
        let unexplained: Vec<usize> = compared
            .unexplained_original_lines
            .iter()
            .map(|line| line.get() - 1)
            .collect();
        assert_eq!(unexplained, [1, 2_500, lines - 1]);
        // Equal lines pair across the inserted one; changed and inserted
        // lines pair with nothing.
        assert_eq!(compared.reference_lines[0], Some(0));
        assert_eq!(compared.reference_lines[2_499], Some(2_499));
        assert_eq!(compared.reference_lines[2_501], Some(2_500));
        assert_eq!(compared.reference_lines[lines], Some(lines - 1));
        assert_eq!(compared.reference_lines[1], None);
        assert_eq!(compared.reference_lines[2_500], None);
    }

    /// A gap still past the bound with no line unique to anchor on is aligned
    /// position by position: equal positions pair, and each differing one is
    /// a removed line beside an added one.
    #[test]
    fn a_gap_with_no_unique_line_is_aligned_by_position() {
        let lines = 5_000;
        let reference: Vec<&str> = vec!["pass"; lines];
        let mut crozier = reference.clone();
        crozier[0] = "first = 1";
        crozier[lines - 1] = "last = 1";
        let ops = align_lines(&reference, &crozier);
        let equal = ops.iter().filter(|op| matches!(op, Op::Equal(..))).count();
        assert_eq!(equal, lines - 2);
        assert!(ops.contains(&Op::Delete(0)) && ops.contains(&Op::Insert(0)));
        assert!(ops.contains(&Op::Equal(1, 1)) && ops.contains(&Op::Equal(lines - 2, lines - 2)));
        let compared = compare_file_with_origins(
            &Context::default(),
            "module.py",
            &crozier.join("\n"),
            &reference.join("\n"),
        )
        .unwrap();
        assert_eq!(compared.reference_lines[1], Some(1));
        assert_eq!(compared.reference_lines[0], None);
        assert_eq!(
            compared
                .unexplained_original_lines
                .iter()
                .map(|line| line.get() - 1)
                .collect::<Vec<_>>(),
            [0, lines - 1]
        );
    }
}
