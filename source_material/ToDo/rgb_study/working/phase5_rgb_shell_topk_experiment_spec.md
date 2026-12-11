# Phase 5 RGB shell-cache and exact top-K experiment

## Purpose

Reduce RGB fallback query time without changing the CubeCode policy, candidate quotas, candidate ordering, record format, or exact round-trip behavior.

The experiment targets two operations inside `rgb_bin_candidates`:

1. repeated shell-content discovery for RGB sources that share a bin center;
2. sorting every gathered RGB value when only the first 256 ordered values are required.

The experiment must use new implementation files. The validated RGB implementation remains the reference oracle.

## Why dpisha is the next target

The dpisha profile shows that RGB retrieval, rather than sparse retrieval or shape scoring, limits total policy speed:

| Measure | dpisha width 256 |
|---|---:|
| Palette colours | 41,693 |
| Populated RGB bins | 22,388 |
| Full encode/decode | 78.858 s |
| RGB query time | 59.006 s |
| RGB share of full time | 74.83% |
| Distinct RGB queries | 15,056 |
| RGB time per distinct query | 3.919 ms |
| Populated bins visited | 6,074,531 |
| Populated bins per query | 403.46 |
| Shape signature time | 0.771 s |
| Shape scoring time | 0.200 s |

The sparse-site backend reduced dpisha sparse queries by only 5.79% and candidate entries by 8.70%. Most queried RGB sources therefore occupy distinct sparse sites. This explains the modest 9.44% full-policy reduction from 78.560 s to 71.142 s. Further sparse-key work is not the main opportunity on this image.

## Reference semantics

The reference query is `tct_phase5_rgb_bins.rgb_bin_candidates`.

For a source colour `s`, define its RGB tuple as `(R_s,G_s,B_s)` and its bin centre as

```text
c(s) = (floor(R_s / 4), floor(G_s / 4), floor(B_s / 4))
```

The reference visits Chebyshev shells around `c(s)`. It gathers palette values from populated bins. It orders gathered values by

```text
K(s, v) = (D(s,v), v)
D(s,v) = (R_s-R_v)^2 + (G_s-G_v)^2 + (B_s-B_v)^2
```

The query returns the first 256 values under `K`, or all gathered values when fewer than 256 exist. Once at least 256 values exist, it certifies the result when the lower bound for every unvisited populated bin is strictly greater than the distance of the current 256th value.

The experiment must preserve:

- RGB bin width 4;
- shell traversal and boundary handling;
- lower-bound certification rule, including strict `>` comparison;
- value tie-break by packed integer RGB value;
- final result list order;
- query-cache key `(packed_RGB_source, max_candidates, shell_budget)`;
- exact candidate limit of 256 in the RGB layer.

A cache keyed only by sparse site is prohibited. Low RGB bits can change both `D(s,v)` and tie order within one sparse site.

## Experiment modules

Create a new module, for example:

```text
/home/ubuntu/tct_phase5_rgb_shell_topk_experiment.py
```

Do not modify `tct_phase5_rgb_bins.py` during the experiment. The new module should expose the same query contract:

```python
rgb_bin_candidates(index, source) -> list[int]
```

It should also expose explicit variant names and counters so each optimization can be enabled independently.

### Variant 0: reference

Delegate to the existing RGB implementation. This is the correctness oracle and establishes the baseline timing on the same process and same image.

### Variant 1: shell-content cache only

Cache shell contents independently from final source results.

Recommended key:

```text
(center_bin, radius)
```

The cached value should be an immutable tuple of all palette values in populated bins on that exact shell. The cache must not include the source RGB value because all sources in the same bin share the shell geometry.

Two implementation levels should be measured separately:

- **S1, conservative:** cache shell values but continue using the reference `set.update` and final full sort.
- **S2, duplicate-free:** assert at index construction that each palette value occurs in exactly one RGB bin. Then concatenate shell tuples without a set, because bins form a disjoint partition of the palette. The final ordering still comes from the exact distance key, so shell tuple order does not affect output.

The first implementation should retain the conservative set path. S2 may be enabled only after the assertion passes on every real-image fixture.

Required shell counters:

```text
source_queries
final_query_cache_hits
unique_source_bins
shell_cache_requests
shell_cache_hits
shell_cache_entries
shell_values_materialized
populated_bins_visited
values_gathered
```

The harness must report both full cache size and estimated stored-value count. An optional deterministic LRU cap may be tested later, but the first comparison must use an uncapped cache so the pure reuse effect is measurable.

### Variant 2: exact bounded top-K only

Keep reference shell traversal and gathering. Replace

```python
sorted(gathered, key=distance_key)
```

with an exact bounded selection operation such as

```python
heapq.nsmallest(256, gathered, key=distance_key)
```

The returned sequence must be checked against the reference full sort, not merely compared as a set. `heapq.nsmallest` is acceptable only if its returned order equals the sorted sequence under the same total key `(distance, packed_value)`.

Precompute RGB tuples for indexed palette values so the distance key does not repeatedly unpack every packed integer. This should be a separate subvariant because it changes the cost of the key function rather than the selection algorithm.

Required top-K counters:

```text
sort_calls
sort_input_values_total
sort_input_values_max
bounded_selection_calls
bounded_selection_input_values_total
key_evaluations
certification_checks
```

The certification distance must be taken from the selected element at index 255. The shell radius and lower-bound calculation must remain unchanged.

### Variant 3: shell cache plus exact bounded top-K

Combine the individually validated changes. Do not add any further semantic or policy change in this variant.

The expected comparison matrix is:

| Variant | Shell cache | Duplicate-free gather | Bounded top-K | Precomputed tuples |
|---|---:|---:|---:|---:|
| V0 reference | no | no | no | no |
| V1 S1 | yes | no | no | no |
| V2 S2 | yes | yes | no | optional |
| V3 | no | no | yes | yes |
| V4 combined | yes | validated S2 | yes | yes |

## Deterministic correctness protocol

For every queried source in the actual dynamic policy stream, compare each experimental result with the reference list:

```python
assert experimental_candidates == reference_candidates
```

Also compare:

1. RGB query result lists for all stream queries, including repeated sources.
2. Full policy record lists.
3. Full policy record SHA-256.
4. Exact encode/decode round-trip.
5. Rank histogram, literal count, weighted mean rank, and maximum rank.
6. Relation-supported records against the unchanged Phase 4 v2 path.
7. RGB query statistics, including certification and maximum shell radius.

The reference and experimental indexes must be built from the same resized pixel buffer and palette. The policy must use the same sparse backend for both comparisons so sparse timing does not contaminate the RGB experiment.

The harness must fail closed on the first candidate mismatch and print:

```text
source
source_bin
reference_prefix
experimental_prefix
first_difference_index
reference_distance
experimental_distance
```

## Real-image test matrix

### Pilot

Run first on dpisha at width 256. This is the primary workload because RGB queries consume most of the policy time and the sparse-site optimization has low reuse.

Run second on Masai Mara at width 256. This checks that the result is not specific to a high-colour image.

### Regression set

After the pilot passes, run:

- dpisha, width 256;
- Masai Mara, width 256;
- BV2, width 256;
- OtOb, width 256;
- dpisha and Masai Mara at width 512 if runtime permits.

The first pass should use the actual dynamic policy stream. A secondary palette-query stress run may sample all palette values, but it must remain separate from the policy result.

## Timing protocol

Use fresh Python subprocesses for each variant. Record:

```text
build_wall_seconds
query_wall_seconds
full_policy_wall_seconds
user_seconds
peak_rss
```

Separate these measurements:

- RGB index/bin construction;
- RGB query execution;
- full policy encode/decode;
- sparse retrieval replay;
- total process time.

Do not infer full-policy speedup from RGB replay speedup. The final report must show both.

## Memory and cache controls

The shell cache can grow with the number of distinct `(bin_center, radius)` requests. The experiment must report:

```text
shell_cache_entries
shell_cache_value_references
shell_cache_unique_values
estimated_bytes
final_query_cache_entries
peak_rss
```

Use immutable tuples for cached contents. Do not cache mutable lists. Keep each variant’s cache isolated. Never reuse a cache between images, widths, or shell budgets.

The initial experiment uses an uncapped shell cache to measure maximum reuse. If the combined variant is faster but exceeds the memory budget, add a deterministic bounded cache as a separate experiment. Eviction is permitted because it changes timing only, not candidate results.

## Expected bottleneck mechanisms

The current dpisha profile indicates three likely costs:

1. **Shell traversal:** 6.07 million populated-bin visits across 15,056 distinct RGB queries.
2. **Distance-key evaluation:** each gathered value repeatedly unpacks RGB channels and computes three squared differences.
3. **Full sorting:** every gathered value is sorted even though only 256 values are retained.

Shell caching targets the first cost only when policy sources share RGB bin centres or when shell prefixes recur. Precomputed tuples and bounded top-K target the second and third costs for every distinct RGB query. This is why the combined experiment should be more useful on dpisha than another sparse-site key refinement.

## Acceptance gates

A variant may advance only if:

- every candidate list equals the reference list exactly;
- every full-policy record hash equals the reference hash;
- exact round-trip remains true;
- relation-path records remain unchanged;
- all certification decisions remain unchanged;
- peak memory and cache cardinalities are reported;
- query-time and full-policy-time measurements come from fresh subprocesses;
- the result is reported per image rather than generalized to all images.

A variant may be recommended for integration only when it reduces full-policy wall time on dpisha and does not introduce a material regression on Masai Mara or OtOb. If shell caching adds memory without reducing total policy time, retain bounded top-K and tuple precomputation as separate candidates rather than forcing the combined design.

## Next decision after the experiment

- If V3 gives most of V4’s speedup, integrate bounded selection and tuple records first.
- If V1 gives a large reduction in RGB query time with acceptable memory, integrate shell-content caching next.
- If V4 improves RGB replay but not full policy time, profile policy merge and rank lookup before changing quotas or family order.
- Shape optimization remains lower priority until the RGB experiment reduces the dominant 59-second dpisha component.
