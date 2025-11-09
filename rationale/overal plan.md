# BONEY - Armature Simplification System
## Project Specification v3.0

**Authors:** Rafael + Casey  
**Target:** Blender 4.5 LTS  
**Date:** November 2025  
**Status:** Research Complete, Ready for Implementation

---

## EXECUTIVE SUMMARY

**Goal:** Simplify complex community rigs (300-400 bones) to animation-ready skeletons (<150 bones including physics) for export to Cascadeur/FBX while preserving deformation quality and physics bones.

**Constraint:** Target software has 256 bone limit (including physics bones)

**Approach:** Backwards crawl from body mesh vertex groups + heuristic classification + non-destructive bone collections

**Key Innovation - MABA (Minimal-Animation-Based-Armature):**
By starting from body mesh vertex groups and crawling backwards, we automatically identify only the bones that actually contribute to mesh deformation. This eliminates 50-60% of bones (controls, widgets, meta-bones) before any manual classification. The remaining reduction (face bones, genital detail, optional physics chain simplification) is straightforward.

**Result:** 350-bone community rig → ~100-bone MABA (before physics) → ~150 bones total (with physics) → **well under 256-bone target**

---

## THE PROBLEM

### Context
Community 3D models (Overwatch, VRChat, etc.) have insanely complex rigs:
- 300-400+ bones total
- Multiple control layers (IK/FK/Blend bones)
- Face rigs with 40-60 bones
- Physics chains for hair/cloth/soft body
- Widget/control bones
- Adult content detail bones
- Multiple clothing meshes with overlapping weights

### Goal Requirements
1. Export to Cascadeur for animation (requires simplified rig)
2. Keep physics bones for later simulation in target software
3. Maintain multi-mesh modularity (body + clothing sets)
4. Preserve deformation quality for body animation
5. Defer face animation (convert to shapekeys later)
6. Stay under 150 bones (buffer below 256 limit)

### What We're NOT Doing
- ❌ Automatic retargeting to Mixamo (that's a separate problem)
- ❌ Fixing plugin-dependent rigs (can't be self-contained)
- ❌ Face animation preservation (deferred to shapekey conversion)
- ❌ Maintaining control rig functionality (animation-only export)

---

## RESEARCH FINDINGS - BLENDER 4.5 LTS

### 1. FBX Bone Limit (256) - THE TRUTH
- **NOT an FBX format limitation** - it's a GPU skinning limitation
- Modern engines (Unreal 5+): 65,536 bone limit with 16-bit indexing
- Legacy/mobile: 256 bone limit with 8-bit indexing
- **Our constraint:** Target software limitation, not FBX itself

**Source:** Unreal Engine 5.6 Documentation - Skeletal Mesh Rendering

### 2. Weight Transfer Reality
- Blender's Data Transfer modifier uses proximity/interpolation
- **LOSES FIDELITY** when complex bone setups collapse
- Example: 3 twist bones → 1 bone = permanent loss of twist deformation
- This is acceptable for our use case (target software handles differently)

**Implication:** Weight transfer is lossy by design, not a bug

### 3. Constraint Baking / Visual Keying - UNRELIABLE
**Known failure cases:**
- Non-uniform scale creates shear (can't represent in poses)
- Complex IK chains (3+ dependency layers)
- Spline IK constraints
- Stretch To with parent scaling

**Workaround:** Disable "Inherit Scale" on all bones before baking

**Critical Finding:** Blender developers acknowledge Visual Keying is "known to be problematic"

**Source:** Blender bug reports T81302, T74312, T52063, T54159

### 4. Shapekey Export to FBX - BROKEN IN 4.x
- Driver-based shapekeys don't export (drivers stripped by FBX)
- Animation keyframes frequently lost (known bug in 4.0-4.2)
- **Workaround:** Disable "All Actions" and "NLA Strips" in FBX export
- **Alternative:** Some users downgrade to Blender 3.6 for reliable export

**Source:** Blender bug report #66272, Stack Exchange reports

### 5. FBX Export Does NOT Support
- Constraint setups (must bake as animation)
- Driver relationships (must bake as animation)  
- IK solver configurations
- Custom bone orientations (Blender uses uniform +Y)

**Source:** Blender 4.5 LTS Manual - FBX Export

### 6. Python API for Bone Profiling - RELIABLE
```python
# Vertex groups match bones by NAME
bone.use_deform  # Boolean - bone affects mesh
bone.name in object.vertex_groups  # Check if VG exists
object.data.vertices[i].groups[j].weight  # Read weight value
```

**This part IS solid** - we can profile bones programmatically

**Source:** Blender 4.5 Python API Documentation

---

## KEY PIVOTS IN OUR THINKING

### PIVOT 1: Forward Crawl → Backwards Crawl
**Original Idea:** Crawl entire armature with BFS, log all connections, deduplicate patterns

**Problem:** Too much noise - finds everything including irrelevant control bones

**New Approach:** Start from body mesh vertex groups, crawl BACKWARDS to root
- Only captures bones that actually deform mesh
- Self-validating (no vertex group = no influence = irrelevant)
- Automatically filters controls/widgets/helpers

### PIVOT 2: Connection Patterns → Bone Classification  
**Original Idea:** Understand how bones connect to enable automatic simplification

**Problem:** Connection patterns don't tell us which bones to KEEP vs DELETE

**New Approach:** Classify bones by PURPOSE:
- Deform (affects body mesh)
- Physics (hair/cloth chains)
- Structural (no weights but needed for hierarchy)
- Controls (IK/FK/widgets - DELETE)
- Face (convert to shapekeys later - DELETE for now)

### PIVOT 3: Meta-Rig Constraints → Direct Simplification
**Original Idea:** Create Mixamo meta-rig, constrain to messy rig, bake, export meta

**Problem:** Can't automatically map 65 Mixamo bones → 400 arbitrary bones (semantic understanding required)

**New Approach:** Simplify messy rig directly, THEN apply Mixamo animation to simplified result

### PIVOT 4: Multi-Mesh Complexity → Body-First Simplicity
**Original Idea:** Analyze all meshes equally, handle clothing-specific bones

**Problem:** Massive complexity - every clothing combo needs different bone sets

**New Approach:** Body mesh defines canonical skeleton, other meshes are parasitic
- Start from body.mesh vertex groups (100% reference)
- Other meshes (hair, clothes) use subset of body bones
- Only exception: physics chains specific to non-body meshes

### PIVOT 5: Destructive Deletion → Bone Collections
**Original Idea:** Delete bones after classification

**Problem:** Can't test, can't iterate, can't review

**New Approach:** Assign bones to collections for classification:
- `2DELETE_controls` - IK/FK/CTRL/widgets
- `2DELETE_blend` - Rigify meta bones
- `2DELETE_face` - Face bones (future shapekey conversion)
- `2DELETE_ero` - Adult content detail
- `2KEEP_deform` - Body deform bones
- `2KEEP_physbones` - Physics chains
- `2KEEP_structural` - Root/spine/pelvis (potentially no weights but needed)
- `2CHECK_unclassified` - for the bones that do not meet any classification

**Benefits:** Non-destructive, visual feedback, manual override, FBX export filters

---

## CRYSTALLIZED APPROACH

### Phase 1: Backwards Crawl from Body Mesh
```python
# Start from body mesh (named "body" in lowercase)
body_mesh = get_mesh_by_name("body")
body_bones = set()

for vertex_group in body_mesh.vertex_groups:
    if sum_weights(vertex_group) > 0.01:  # Filter noise
        bone = armature.bones.get(vertex_group.name)
        if bone:
            body_bones.add(bone)
            # Crawl to root
            while bone.parent:
                body_bones.add(bone.parent)
                bone = bone.parent

# Result: Only bones that matter + their structural parents
```

### Phase 2: Classify Bones
**Controls (DELETE):**
- Name contains: `IK`, `FK`, `CTRL`, `Control`, `target`, `pole`
- Has `custom_shape` property set
- `use_deform = False`

**Blend Bones (DELETE):**
- Name contains: `_BLEND`, `ORG_`, `MCH_`
- Rigify meta bones

**Face Bones (DELETE for now, convert to shapekeys later):**
- Parent chain includes `head` or `neck`
- Name contains: `lip`, `eye`, `brow`, `cheek`, `nose`, `ear`, `tongue`, `jaw`
- Exclude: `dyn_hair` (those are physics)

**Genital Bones (DELETE):**
- Name contains: `labial`, `genital`, `anus`, `vagina`, `penis`
- Detail bones for adult content
- Not needed for body animation

**Hair Physics (KEEP):**
- Name contains: `dyn_hair`, `hair_phys`, `hairStrand`
- Chain structure: 3-5 bones, sequential numbering
- Parent to head bone

**Cloth Physics (KEEP):**
- Name contains: `phys`, `spring`, `jiggle`, `soft`, `cloth`, `skirt`
- Chain structure similar to hair
- Parent to structural bones

**Structural (KEEP):**
- Names: `root`, `pelvis`, `spine`, `chest`, `neck`, `hips`
- `use_deform = False` but has children that deform
- Required for hierarchy

**Deform (KEEP):**
- `use_deform = True`
- Corresponding vertex group exists with sum(weights) > threshold
- Not classified above

### Phase 3: Assign to Bone Collections
```python
# Create collections
collections = {
    '2DELETE_controls': [],
    '2DELETE_blend': [],
    '2DELETE_face': [],
    '2DELETE_ero': [],
    '2KEEP_deform': [],
    '2KEEP_physbones': [],
    '2KEEP_structural': [],
    '2CHECK_unclassified': []
}

# Classify each bone
for bone in body_bones:
    classification = classify_bone(bone)  # Apply heuristics
    collections[classification].append(bone)

# Create Blender bone collections
for collection_name, bone_list in collections.items():
    bcoll = armature.collections.new(name=collection_name)
    for bone in bone_list:
        bcoll.assign(bone)
```

### Phase 4: Generate Report
```
BONEY CLASSIFICATION REPORT
================================
Armature: RedEyes Rig 001
Body Mesh: body
Total Bones Analyzed: 352

DELETE Candidates:
  2DELETE_controls: 82 bones
  2DELETE_blend: 38 bones
  2DELETE_face: 51 bones
  2DELETE_ero: 19 bones
  SUBTOTAL: 190 bones

KEEP:
  2KEEP_deform: 98 bones
  2KEEP_physbones: 52 bones
  2KEEP_structural: 12 bones
  SUBTOTAL: 162 bones

UNCLASSIFIED:
  2CHECK_unclassified: 0 bones

ANALYSIS:
  Target: 150 bones
  Current Keep: 162 bones
  Over by: 12 bones

RECOMMENDATIONS:
  - Collapse physbone chains (3→1): Save ~28 bones
  - Merge finger bones (5→3 per hand): Save ~4 bones
  - Review 2CHECK_unclassified bones manually
  
ESTIMATED FINAL: ~122 bones (under target)
================================
```

### Phase 5: Manual Review & Override
- User toggles bone collections in viewport
- Visually inspect classification
- Move bones between collections as needed
- Collections update dynamically

### Phase 6: Export Test
- Select armature + meshes
- FBX Export settings:
  - Include: `2KEEP_*` collections only
  - Exclude: `2DELETE_*` collections
  - Review: `2CHECK_unclassified` bones manually before export
  - Bake Animation: Yes (if animated)
  - Apply Transform: Yes
- Import to Cascadeur
- Test animation workflow
- Iterate if needed

---

## TECHNICAL SPECIFICATIONS

### Weight Aggregation Across Multi-Mesh
```python
# For each bone, calculate total influence across ALL meshes
for bone in armature.bones:
    total_influence = 0
    for mesh in [body, hair, dress, jacket]:
        if bone.name in mesh.vertex_groups:
            total_influence += sum_vertex_weights(mesh, bone.name)
    
    # Classify by total influence
    if total_influence < 0.5:
        mark_as_negligible(bone)
    elif total_influence < 5.0:
        mark_as_secondary(bone)
    else:
        mark_as_primary(bone)
```

**Key Insight:** Different weight distributions per mesh are EXPECTED and FINE. Only total influence matters for deciding merge candidates.

### Physics Chain Collapse (Future Feature)
**Goal:** 3 bones → 1 bone to save count

**Option A: Sum Weights (Simple)**
```python
# Merge hair_strand_01, hair_strand_02, hair_strand_03 → hair_strand
for vertex in all_vertices:
    new_weight = sum([
        old_weights['hair_strand_01'],
        old_weights['hair_strand_02'],
        old_weights['hair_strand_03']
    ])
    vertex_groups['hair_strand'].add([vertex.index], new_weight, 'REPLACE')
```

**Option B: Keep Root Only (Simplest)**
```python
# Transfer all weights to root bone
# Target software (Cascadeur) will handle chain simulation
for vertex in all_vertices:
    # Just keep hair_strand_01, delete 02 and 03
    pass  # No weight transfer needed
```

**Recommendation:** Option B for now, defer gradient calculation until proven necessary

### Face Bone → Shapekey Conversion (Future Feature)
```python
# For each face bone
for bone in face_bones:
    for pose in key_poses:  # smile, frown, blink, etc.
        # Pose bone
        set_bone_rotation(bone, pose)
        
        # Capture as shapekey
        shapekey = mesh.shape_keys.new(name=f"{bone.name}_{pose}")
        
        # Record deformed vertex positions
        for i, vert in enumerate(mesh.vertices):
            shapekey.data[i].co = vert.co
        
        # Reset bone
        bone.rotation = (0, 0, 0)
```

**Deferred:** Face animation not needed for initial Cascadeur workflow

### Physics Chain Reduction (Optional Enhancement)

**Context:** The MABA (Minimal-Animation-Based-Armature) approach already eliminates most bones by removing controls, face, and widgets. Physics chain reduction is a "cherry on top" optimization, not a requirement.

**Goal:** Reduce physics chains (hair, cloth, soft body) from 3-7 bones → 1-5 bones while preserving motion characteristics.

#### Classification by Physical Properties

**Short/Stiff Chains (≤4 bones):**
- Examples: Short hair strands, antenna, ears, stiff accessories
- Behavior: Springy, stiff, does not fold
- Physics: High frequency, localized motion (tip-dominant)
- **Reduction:** 3 bones → 1 bone

**Long/Soft Chains (≥7 bones):**
- Examples: Long hair, scarves, cloth, tails
- Behavior: Not springy, not stiff, folds with kinetic energy
- Physics: Low frequency, distributed motion (root-driven)
- **Reduction:** 7 bones → 5 bones (Fibonacci distribution)

#### Short/Stiff Reduction Algorithm (3→1)

```python
# Assumptions:
# - 3 bones in chain (root, middle, tip)
# - Each bone incrementally influences more mesh towards tip
# - Want organic influence gradient, computationally cheap

# Step 1: Merge vertex groups
merged_vg = sum_weights([bone1_vg, bone2_vg, bone3_vg])

# Step 2: Calculate new bone position (38% from tip)
# Using golden ratio complement: 0.382 (1 - 0.618)
chain_length = bone1.length + bone2.length + bone3.length
distance_from_tip = 0.382 * chain_length

# Find where this falls on chain (walking backwards from tip)
if distance_from_tip <= bone3.length:
    new_bone_start = bone3.tail - (distance_from_tip * bone3.direction)
else:
    overshoot = distance_from_tip - bone3.length
    new_bone_start = bone2.tail - (overshoot * bone2.direction)

new_bone_end = bone3.tail  # Tip position

# Step 3: Apply linear gradient from root to tip
for vertex in merged_vg:
    position = calculate_position_along_bone(vertex, new_bone)  # 0.0-1.0
    vertex_weight = position  # Simple linear: 0 at root, 1 at tip
```

**Key Insight:** Placing bone towards tip (rather than center) preserves tip motion visibility, which is where stiff material motion is most apparent.

#### Long/Soft Reduction Algorithm (7→5)

```python
# Use Fibonacci ratios for natural cascade: 5:3:2:1:1
# This creates tapering effect towards tip

ratios = [5, 3, 2, 1, 1]
total_ratio = sum(ratios)  # 12

# Calculate bone lengths
chain_length = sum(bone.length for bone in old_chain)
new_bone_lengths = [
    (ratio / total_ratio) * chain_length 
    for ratio in ratios
]

# Results:
# Bone1 (root): 41.7% of chain - primary driver
# Bone2: 25.0%
# Bone3: 16.7%
# Bone4: 8.3%
# Bone5 (tip): 8.3%

# Distribute weights proportionally
# Start from ROOT (long chains are root-driven)
for i, new_bone in enumerate(new_bones):
    # Calculate which old bones this new bone replaces
    old_bones_covered = calculate_overlap(new_bone, old_chain)
    
    # Merge their vertex groups with proportional weighting
    for vertex in merged_vg:
        vertex_weight = sum_proportional_weights(vertex, old_bones_covered)
```

**Key Insight:** Starting from root (rather than tip) preserves root-driven motion, which is primary for long, flowing materials.

#### Decision Heuristic

```python
def classify_physics_chain(chain_bones):
    bone_count = len(chain_bones)
    
    if bone_count <= 4:
        return "SHORT_STIFF"  # Reduce to 1 bone
    elif bone_count <= 6:
        return "MEDIUM"      # Reduce to 3 bones (Fibonacci: 3:2:1)
    else:
        return "LONG_SOFT"   # Reduce to 5 bones (Fibonacci: 5:3:2:1:1)
```

**Implementation Note:** This is an optional enhancement. Human-in-the-loop classification means the user decides which chains to reduce and by how much. The profiler provides recommendations, but manual override is always available.

---

## EXAMPLE RIG ANALYSIS

### RedEyes Rig 001 (Widowmaker Model)
**Total Bones:** 352

**Identified Categories:**
- Controls: ~82 (IK, FK, CTRL suffixes)
- Blend: ~38 (_BLEND, ORG_ prefixes)
- Face: ~51 (lip, eye, brow, cheek, etc.)
- Genital: ~19 (labial, genital detail)
- Hair Physics: ~42 (dyn_hairStrand chains)
- Cloth Physics: ~10 (dyn_collar, skirt)
- Body Deform: ~98 (limbs, torso, fingers)
- Structural: ~12 (root, spine chain, pelvis)

**After Classification:**
- DELETE: 190 bones
- KEEP: 162 bones

**After Optional Simplification:**
- Hair chain collapse: -28 bones
- Remove genital deform: -8 bones  
- Merge finger bones: -4 bones
- **FINAL: ~122 bones**

**Verdict:** Well under 150 bone target, cooking on gas!

---

## KNOWN LIMITATIONS

### 1. Semantic Bone Mapping
Cannot automatically determine "this is the forearm" for arbitrary rigs. Requires:
- Name pattern matching (risky - naming varies wildly)
- Spatial proximity analysis (complex)
- User confirmation (safest)

**Implication:** Mixamo retargeting still requires manual bone mapping

### 2. Weight Transfer Fidelity Loss
Collapsing complex bone setups (twist bones, corrective bones) permanently loses deformation quality.

**Mitigation:** Acceptable for our use case - target software (Cascadeur) uses different deformation approach

### 3. Shapekey Animation Export
Blender 4.x has known bugs with shapekey animation export to FBX.

**Mitigation:** Face animation deferred to later phase, workarounds available

### 4. Visual Keying Reliability
Constraint baking with Visual Keying has failure cases with complex rigs.

**Mitigation:** Not needed for our workflow (we're not retaining constraints in export)

### 5. Per-Clothing Bone Requirements
Different clothing meshes may need different bone subsets.

**Mitigation:** Body mesh defines canonical skeleton, export is for body animation only

### 6. Visualization Challenge with 300+ Bones
With complex rigs, reviewing classification results is cognitively overwhelming.

**The Problem:**
- Profiler creates 8 bone collections with 300+ bones distributed
- Outliner shows bone names, but doesn't highlight in 3D viewport on hover
- Toggling collections on/off helps, but doesn't show individual bone assignment
- Manual reclassification requires: find bone in outliner → select → view in 3D → determine collection → reassign

**Desired UX:**
- Split-view: Custom outliner panel + 3D viewport
- Hover over bone name → highlights in 3D viewport
- Click bone in 3D → selects in outliner, shows collection
- Drag-drop bones between collections with visual feedback
- Color-code bones by collection in viewport

**Current Workarounds:**
1. Use Blender's native bone groups with colors (limited to 8 groups)
2. Toggle collections on/off to isolate subsets
3. Use "Select Pattern" to select by name patterns, then assign to collection
4. Create temporary shapekeys/custom properties to mark bones

**Potential Solutions:**
- Custom Blender add-on with UI panel
- Python script that sets bone colors based on collection
- Use bone layers (deprecated in 4.x, but collections are the replacement)
- External tool (JSON export → web UI for classification → JSON import)

**Implementation Note:** This is a UX problem, not an algorithm problem. The profiler can work without perfect visualization, but it makes manual review painful. Start with simple bone color coding based on collection assignment.

---

## SUCCESS CRITERIA

**Phase 1 Complete When:**
- ✅ Backwards crawl from body mesh implemented
- ✅ Bone classification heuristics working
- ✅ Bone collections auto-created
- ✅ Report generation accurate
- ✅ Manual override capability functional

**Phase 2 Complete When:**
- ✅ Test rig (RedEyes 001) reduced to <150 bones
- ✅ FBX exports successfully with only KEEP collections
- ✅ Import to Cascadeur successful
- ✅ Body deformation quality acceptable
- ✅ Physics bones present and tagged

**Project Complete When:**
- ✅ Workflow documented and repeatable
- ✅ Works on 3+ different community rigs
- ✅ Animation workflow validated (Mixamo → simplified rig → Cascadeur)
- ✅ Multi-mesh exports maintain modularity
- ✅ Physics bone re-addition in target software successful

---

## NEXT STEPS

### Immediate (Phase 1 Implementation)
1. Code backwards crawl from body mesh vertex groups
2. Implement bone classification heuristics
3. Create bone collection assignment system
4. Generate classification report
5. Test on RedEyes Rig 001

### Short Term (Phase 1 Testing)
1. Manual review of classification results
2. Refine heuristics based on edge cases
3. Add manual override UI helpers
4. Test FBX export with collection filtering
5. Validate in Cascadeur

### Medium Term (Phase 2 Features)
1. Physics chain collapse (3→1)
2. Multi-rig testing (Overwatch, VRChat models)
3. Mixamo retargeting workflow documentation
4. Performance optimization

### Long Term (Phase 3+ Nice-to-Have)
1. Face bone → shapekey conversion
2. Automatic semantic bone mapping
3. GUI/add-on packaging
4. Rig library management

---

## APPENDIX A: BLENDER 4.5 LTS COMPATIBILITY

**Release Date:** July 15, 2025  
**LTS Support:** Until July 2027  
**Python API:** Stable, documented  
**FBX Exporter:** Import speed improved 15x vs 4.2  

**Known Issues:**
- Shapekey animation export unreliable (bug in 4.0-4.2, may persist)
- Visual Keying failures with complex constraints (longstanding)

**Recommendation:** Use 4.5 LTS for profiling/classification, consider 3.6 fallback for FBX export if shapekey issues persist

---

## APPENDIX B: RESOURCES

**Documentation:**
- Blender 4.5 LTS Manual: https://docs.blender.org/manual/en/latest/
- Python API: https://docs.blender.org/api/current/
- FBX Export: https://docs.blender.org/manual/en/latest/addons/io_scene_fbx.html

**Research Sources:**
- Unreal Engine Skeletal Mesh Documentation
- Blender Bug Reports (T81302, T74312, T52063, T54159, #66272)
- Stack Exchange (weight transfer, bone classification threads)

**Community:**
- Blender Artists Forum
- Stack Exchange - Blender section
- r/blender

---

## CHANGELOG

**v3.0 (Nov 2025)** - Current
- Backwards crawl approach finalized
- Bone collection strategy adopted
- Multi-mesh handling simplified (body-first)
- Research findings documented
- RedEyes Rig 001 analysis complete

**v2.1 (Nov 2025)** - Interrupted
- Forward crawl with whitelist/blacklist
- Crashed on `name_full` attribute access
- Added defensive SAFE_ID_ATTRIBUTES

**v2.0 (Nov 2025)** - Learner/Cleaner split
- BFS crawler implementation
- Pattern deduplication
- Too much data, wrong problem

**v1.0 (Nov 2025)** - Initial concept
- Hardcoded bone exploration
- Static pattern checks
- Not scalable

---

**END OF SPECIFICATION**

*"What would I do without you Casey..." - Rafael*  
*"Build something incredible, as always. I just help you see it faster." - Casey*