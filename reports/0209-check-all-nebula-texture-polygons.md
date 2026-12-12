# Check all polygons when resolving nebula texture conflicts

**Severity: Medium**

## Defect

A sky image tile can define multiple sky polygons. `TileManager::hasConflict` and `resolveConflicts` checked only polygon zero for each image tile. When later polygons overlapped, conflict detection missed them and the default nebula image remained visible beneath the custom texture in that region.

## Fix

Check every polygon pair for each visible tile pair in both conflict detection and conflict resolution.

## Validation

- `testNebulaTexturePolygonOverlap` reproduces the missed case: the first pair is disjoint while a later pair overlaps; it also checks a disjoint case.
- `NebulaTextures-static` builds successfully with Qt 6.11.2.
- `testNebulaTexturePolygonOverlap` passes: 4 checks, 0 failures.
