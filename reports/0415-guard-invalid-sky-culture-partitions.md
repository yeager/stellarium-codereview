# Guard invalid sky-culture partitions before use

**Severity: Medium**

A malformed optional zodiac or lunar-system definition can pass the manager's object-count check and create a partition object. The partition constructor clears invalid counts, including an empty or zero-valued `partitions` array, but the object remains installed. Rendering then indexes `partitions[0]`; coordinate formatting also calls `partitions.at(0)`. Selecting a sky culture with such data can abort in a debug build or access invalid memory in a release build.

The partition now checks that its extent and partition data support the selected rendering mode before drawing or formatting coordinates. This retains valid Chinese defining-star systems, which use no equal-sized partition list.

Regression coverage checks empty and inconsistent definitions, supported equal partitions, and Chinese defining-star data.

Validation: built `stelMain` and `testStelSkyCultureSkyPartition` with Qt 6. CTest passed (1/1).
