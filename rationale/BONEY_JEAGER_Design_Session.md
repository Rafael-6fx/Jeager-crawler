# BONEY & JEAGER Design Session
## Strategic Architecture Discussion - Nov 7, 2025

**Participants:** Rafael + Casey  
**Context:** Tree comparison visualization fixes led to fundamental architecture discussions  
**Duration:** Deep dive session on JEAGER's core value proposition

---

## Executive Summary

Started fixing tree visualization in BONEY crawler. Discovered critical insights about the entire JEAGER architecture through discussion of foot bone parenting issues. Clarified JEAGER's value proposition: **not complete automation, but intelligence amplification** - structured analysis tooling that reduces manual rig analysis from 16 hours to 45 minutes per model.

**Key Pivot:** JEAGER isn't about automatic bone classification. It's about presenting comprehensive multi-modal analysis that lets humans make informed decisions 10x faster.

---

## Initial Premises

BONEY is a temporary name and we will at *some point* swerve towards original JEAGER naming convention.

### Premise 1: MABA (Minimal Animation-Based Armature)
**Initial understanding:** Simplify complex rigs (300+ bones) to animation-ready skeletons (<150 bones) by:
- Crawling backwards from body mesh vertex groups
- Classifying bones (DELETE vs KEEP)
- Exporting pruned rig to FBX

**Problem identified:** Weight transfer loses deformation quality, constraint baking is unreliable

### Premise 2: Three-Layer Architecture
**The actual workflow:**
```
MIXAMO FBX (animation source, universal)
    ↓ [retarget - easy, similar structure]
RIGIFY META-RIG (animation receiver, standardized)
    ↓ [constraints/drivers - auto-generated]
ORIGINAL MANIAC RIG (deformation, custom work preserved)
    ↓ [existing perfect weights - unchanged]
MESH (body + clothing + shapekeys)
```

**Value:** Non-destructive, preserves all original work, provides animation portability

### Premise 3: BONEY as Detection Layer
**Role:** Phase 1 of JEAGER - the "Hound" system that crawls and classifies armatures
- HierarchyHound - bone structure
- DeformHound - mesh influence
- ConstraintHound - control systems
- etc.

---

## Critical Insights

### Insight 1: Broken Parenting Doesn't Break Everything

**Discovery:** Maniac rig has foot IK parented to root (structurally weird) instead of shin (logically correct).

**Initial concern:** Does broken hierarchy make JEAGER impossible?

**Realization:** 
- Constraints operate in world space - hierarchy becomes less relevant
- Control bones get deleted anyway (classified as DELETE)
- Only **deform bone hierarchy** matters for mapping to Rigify
- Spatial proximity > hierarchical correctness for constraint-based driving

**Conclusion:** Fix obvious broken hierarchies, but don't get paralyzed by control rig weirdness.

---

### Insight 2: Compensation Bones vs Sophistication Bones

**The problem:** Helper bones exist for two completely different reasons:

#### Compensation Bones (Bandaids)
- **Purpose:** Fix bad joint placement after weights are already painted
- **Example:** Knee joint placed too high → add KneeHelper to shift pivot down
- **Characteristics:** Short, minimal weights, single child, names like "Helper/Pivot/Joint"
- **Decision:** DELETE - these are technical debt

#### Sophistication Bones (Quality)
- **Purpose:** Add deformation quality (twist, bend, muscle bulge)
- **Example:** Shoulder twist bone prevents candy-wrapper deformation
- **Characteristics:** Significant weights, rotation on specific axis, deliberate placement
- **Decision:** Convert to corrective shapekeys, then remove from skeleton

**Key Detection Challenge:** Length and weight alone can't distinguish these - context matters.

---

### Insight 3: Proportion Mismatch is Fundamental

**The problem:** Mixamo animations come in "Dave" (standard human) proportions.

**Widowmaker reality:**
- Thighs: 44% longer than Dave
- Hips: 15% wider
- Torso: 12% shorter
- Shoulders: 8% narrower
- **Classification:** waifu/enderman/dave hybrid

**Why this matters:**
- Hand-to-knee poses fail (hand floats above knee)
- Arms crossing fail (hands don't meet)
- Sitting poses fail (knees clip through floor)

**Solution Required:**
1. BONEY measures skeletal proportions
2. Calculate deviations from Dave standard
3. Scale Rigify metarig to match target proportions BEFORE importing Mixamo
4. Now animation retargeting works because proportions match

**Cannot be skipped** - any self-contact or precise reach animation requires proportion matching.

---

### Insight 4: FBX Export Preserves Sophistication via Shapekeys

**What FBX 7.4 supports:**
- ✅ Bones, hierarchy, animation
- ✅ Vertex weights (skinning)
- ✅ **Corrective blend shapes (Pose Space Deformation)**
- ❌ Constraints (stripped)
- ❌ Drivers (lost)
- ❌ Modifiers (baked or lost)

**The sophistication strategy:**
1. Rigify + sophbones create perfect deformation in Blender
2. Bake key poses → corrective shapekeys (e.g., `elbow_bend_90`, `shoulder_twist_45`)
3. Delete sophbones from skeleton
4. Export FBX: simplified skeleton (~60-80 bones) + corrective shapekeys (20-40 shapes)
5. Game engine PSD system drives shapekeys based on bone rotation

**Result:** Quality deformation without bone bloat, engine-friendly export.

---

### Insight 5: The Impossibility of Fully Automated Classification

**The fundamental limit:** 

Cannot programmatically distinguish between:
- **Artistic intent** (exaggerated butt needs helper bone for style)
- **Technical mistake** (helper bone compensates for bad joint placement)

**Variables that make this impossible:**
1. Anatomical correctness (requires medical knowledge database)
2. Style consistency (realistic vs stylized - anatomy negotiable)
3. Artist intent signals (is exaggeration deliberate?)
4. Weight distribution patterns (even split vs gradient)
5. Mesh topology correlation (extra edge loops suggest intentional detail)
6. Animation behavior (unique deformation vs pass-through)

**You can't automate taste.** Even humans argue about "correct" anatomy in stylized models.

**Implication:** JEAGER needs human-in-the-loop, not black-box complete automation.

---

### Insight 6: The Two-Step Workflow is Universal

**Realization:** Animation porting is ALWAYS two steps, regardless of approach:

#### STEP 1: Model Preparation (one-time, varies per model)
- **Path A:** Rig is clean → JEAGER maps to Rigify (automated assistance)
- **Path B:** Rig is messy → Manual rerig to Rigify (human work)
- **Either way:** Result is Rigify-based skeleton scaled to model proportions

#### STEP 2: Animation Import (repeatable, identical for all models)
- Mixamo FBX → Rigify (works because Rigify is standard)
- Rigify drives deformation (constraints OR direct mesh parenting)
- Export when ready

**Key insight:** Complexity is ALWAYS in Step 1. JEAGER doesn't eliminate it - just structures and accelerates it.

**The choice:**
- Fast but lossy: Quick rerig + weight transfer (4-6 hours, quality loss)
- Slow but precise: JEAGER + preservation (3-4 hours with tool, perfect quality)

---

### Insight 7: What's Actually Worth Preserving

**ALWAYS Preserve:**
- ✅ Mesh (the actual artistic work)
- ✅ Vertex weights (if rig structure compatible)
- ✅ Shapekeys (facial, muscle bulges, correctives)
- ✅ Shapekey drivers (Python-driven, bakeable to FBX)

**DON'T Preserve:**
- ❌ Messy bone hierarchies (technical debt)
- ❌ Bandaid/compensation bones (not worth complexity)
- ❌ Weird control rigs (Rigify provides better)
- ❌ Custom constraints (FBX doesn't support anyway)

**Conditional:**
- ⚠️ Sophbones - IF they provide real deformation quality
  - Convert to corrective shapekeys → preserve
  - Otherwise → delete, let Rigify handle it

**The salvage priority:** Artistic value (shapekeys, weights) over technical implementation (bone structure).

---

### Insight 8: JEAGER is Intelligence Amplification, Not complete automation

**The paradigm shift:**

❌ **NOT:** "JEAGER automatically decides what to delete"  
✅ **IS:** "JEAGER structures analysis so humans decide 10x faster"

**Current state (without JEAGER):**
- 328 bones in outliner
- Click each bone → check position, weights, constraints, children
- Try to remember what last 15 bones did
- Make decision... maybe?
- Repeat 327 times
- **Result:** 11-16 hours, brain fog, errors

**With JEAGER (structured multi-modal UI):**
- Color-coded 3D X-ray view (green=keep, red=delete, yellow=uncertain)
- Hierarchical tree with inline metadata
- Weight heatmap ("if I delete this, what breaks?")
- Naming pattern analyzer (batch operations)
- Parenting graph (visual drag-drop with validation)
- Purpose inference with evidence ("68% confident this is twist bone because...")
- Live JSON export of decisions
- **Result:** 45 minutes, informed decisions, reusable templates

**Time savings across 50 models:**
- Without: 800 hours
- With: 37.5 hours  
- **95% reduction + institutional knowledge capture**

---

## Key Gotchas & Warnings

### Gotcha 1: Rig Quality Threshold
**Not all rigs are JEAGER-viable.**

If BONEY detects:
- >30% uncertain bones (can't classify with confidence)
- >20% compensation bones (too many bandaids)
- Fundamentally broken hierarchy

**Recommendation:** Manual rerig faster than trying to salvage with JEAGER.

**BONEY should assess this threshold and warn user.**

---

### Gotcha 2: Proportion Analysis is Non-Negotiable

**Cannot skip for any model with:**
- Self-contact animations (hand to hip, arms cross)
- Precise reach movements (hand to knee, touching face)
- Sitting/bending poses (extreme joint angles)

**Must measure and scale Rigify BEFORE importing Mixamo** - this is Phase 2, depends on BONEY's measurements.

---

### Gotcha 3: Shapekey Baking Quality

**FBX shapekey export is fragile:**
- Blender 4.x has known bugs with shapekey animation export
- Driver-based shapekeys don't export (drivers stripped)
- Some users downgrade to Blender 3.6 for reliable export

**Mitigation:**
- Test export pipeline early
- Validate in target engine (Unreal/Unity/Godot)
- Document working export settings
- Consider alternative: Bake animation to bones, export bones only

---

### Gotcha 4: Baking Sophbones to Shapekeys is Non-Trivial

**The challenge:** Converting bone-driven deformation to blend shapes requires:

1. **Pose sampling strategy:**
   - Which angles to bake? (0°, 45°, 90°, 135°, 180°?)
   - Which axes? (X, Y, Z rotations - combinations explode exponentially)
   - How many samples per bone? (3 samples = fast, 10 samples = thorough)
   - Combined poses? (elbow bend + shoulder twist simultaneously)

2. **Deformation capture:**
   - Mesh must be in correct pose when capturing shapekey
   - Other bones must be in rest pose (isolation)
   - Modifiers must be applied in correct order
   - Vertex positions must be captured in local space

3. **Shapekey naming and metadata:**
   - Must encode bone name + axis + angle (`rShldrTwist_Y_90`)
   - Game engine PSD needs to map bone rotation → shapekey activation
   - FBX export must preserve naming convention
   - Custom attributes for driver hints (engine-dependent)

4. **Quality validation:**
   - How to verify baked shapekey matches original bone deformation?
   - Automated comparison (mesh diff at test poses)?
   - Visual inspection required? (time-consuming)

5. **Performance considerations:**
   - Too many shapekeys = bloated FBX + slow import
   - Too few = quality loss in intermediate poses
   - Game engine blend shape limits (Unity ~100, Unreal ~256)

**Current gap:** JEAGER design assumes this is solvable, but implementation details TBD.

**Possible approaches:**
- A) Manual pose library (artist defines key poses, BONEY bakes them)
- B) Automated sampling (uniform angular intervals, all sophbones)
- C) Importance-based (analyze animation range, sample only used angles)
- D) Hybrid (auto-generate, user reviews/adds missing poses)

**Research needed:** How do AAA studios do this? Existing Blender addons? FBX SDK capabilities?

---

### Gotcha 5: "Dave" Standard Needs Definition

**Current problem:** "Dave" proportions mentioned but not defined.

**Required for BONEY:**
- Canonical measurements for standard human (height, limb lengths, joint widths)
- Source: Mixamo rig measurements? Rigify default metarig? Anthropometric data?
- Format: JSON with bone names → standard lengths

**Without this:** Proportion deviation calculations are meaningless.

---

### Gotcha 5: Pattern Learning Requires Data

**AI-assisted purpose inference needs training:**
- Corpus of analyzed rigs with user corrections
- Pattern matching against known rig types (Rigify, Auto-Rig Pro, VRChat conventions)
- Confidence scoring requires statistical baseline

**Initial version:** Rule-based heuristics only (no ML)  
**Future version:** Learn from user corrections, build confidence models

---

## Architectural Conclusions

### Conclusion 1: BONEY's Expanded Scope

**BONEY is not just a classifier - it's a comprehensive intelligence engine.**

**Phase 1 responsibilities:**
1. **Detect** - Crawl armature, identify all elements
2. **Classify** - Apply heuristics, flag uncertainties with confidence scores
3. **Analyze** - Measure proportions, detect patterns, infer purpose
4. **Structure** - Export to queryable JSON (TargetArmatureBlueprint)
5. **Visualize** - Feed data to JEAGER UI tabs
6. **Learn** - User corrections update confidence models (future)

**Output format: TargetArmatureBlueprint.json**
```json
{
  "model_name": "Widowmaker_Rig_2.0",
  "proportions": {
    "classification": "waifu/enderman/dave",
    "measurements": { "thigh_length": 0.65, ... },
    "deviations_from_dave": { "thigh_length": 1.44, ... },
    "rigify_scaling_factors": { "thigh.L": 1.44, ... }
  },
  "bones": {
    "rShldrTwist": {
      "classification": "sophbone_twist",
      "confidence": 0.68,
      "evidence": ["name_pattern", "rotation_axis", "weight_count"],
      "suggestion": "convert_to_shapekey",
      "spatial_data": { "length": 0.12, "position": [...], ... },
      "hierarchy": { "parent": "rShldrBend", "children": [] },
      "weights": { "vertex_count": 87, "influence_map": [...] }
    }
  },
  "patterns_detected": {
    "*Twist": { "count": 8, "classification": "sophbone_twist" },
    "*IK": { "count": 23, "classification": "control_delete" }
  },
  "quality_assessment": {
    "jeager_viability": "moderate",
    "uncertainty_ratio": 0.22,
    "estimated_manual_review_time": "45 minutes"
  }
}
```

---

### Conclusion 2: JEAGER's Value Proposition (Refined)

**JEAGER is structured analysis tooling for multi-armature animation workflows.**

**Core capabilities:**
1. **Triage & Assessment** - Is this rig salvageable? JEAGER-viable? Rerig recommended?
2. **Multi-Modal Visualization** - X-ray, heatmaps, graphs, hierarchies (all linked)
3. **Guided Decision Making** - Flagged bones with evidence, not black-box complete automation
4. **Knowledge Capture** - Decisions export to reusable JSON templates
5. **Batch Operations** - Apply patterns across similar rigs
6. **Quality Path** - Precision preservation vs quick-and-dirty rerig

**Target users:**
- Animators with library of community models (VRChat, Overwatch, game rips)
- Studios needing repeatable pipeline for Mixamo → custom rigs
- Technical artists who understand rigs but want to eliminate tedious analysis

**NOT for:**
- Non-technical users expecting one-click solutions
- Rigs so broken that manual rerig is faster (BONEY assesses this)
- Production rigs that don't need Mixamo (already have custom animation)

---

### Conclusion 3: The UI is the Product

**BONEY's data is valuable, but the JEAGER UI is what saves time.**

**Required UI capabilities:**
1. **Linked multi-view** - Select bone in outliner → highlights in 3D, graph, heatmap
2. **Filter/search** - "Show only uncertain twist bones with >50 weights"
3. **Batch operations** - "Classify all *IK as DELETE" with undo
4. **Preview mode** - "If I delete this, show before/after deformation"
5. **Decision tracking** - Log all user choices with timestamps, notes
6. **Template system** - Load previous rig's decisions as starting point
7. **Export/import** - Share blueprints, version control in Git

**Implementation priority:**
- Phase 1A: Basic 3D X-ray view with color coding
- Phase 1B: Hierarchical outliner with inline metadata
- Phase 1C: Decision panel with evidence display
- Phase 2: Weight heatmap and preview mode
- Phase 3: Graph view, batch operations, template system

**Without the UI, BONEY is just a fancy report generator.**

---

### Conclusion 4: Workflow Integration Points

**JEAGER fits into existing Blender ecosystem:**

**Input sources:**
- FBX imports (game rips, VRChat models)
- Blend files (community rigs, purchased models)
- Rigify rigs (clean baseline for comparison)

**Output destinations:**
- Game engines (Unreal, Unity, Godot) via FBX
- Cascadeur (animation refinement)
- Back to Blender (iterate with Rigify proxy)

**Compatibility requirements:**
- Blender 3.6+ (LTS versions)
- FBX 7.4 Binary (industry standard)
- Rigify addon (bundled with Blender)
- Optional: VRM export for VRChat

**Integration with existing tools:**
- Weight painting tools (for manual cleanup)
- Shapekey editors (facial animation)
- NLA editor (animation layering)
- Constraints panel (manual override)

---

## Design Decisions

### Decision 1: Human-in-the-Loop is Core Design

**Rejected:** Fully automated bone classification  
**Accepted:** AI-assisted classification with human review

**Rationale:**
- Artistic intent is not programmatically detectable
- Edge cases are too common in community rigs
- User corrections provide training data for future ML
- Humans make better decisions with structured data than alone

**Implementation:** Confidence scores + evidence + flagging system

---

### Decision 2: JSON as Source of Truth

**Rejected:** Storing decisions in Blender scene data (custom properties)  
**Accepted:** External JSON files as canonical format

**Rationale:**
- Version control friendly (Git diffs)
- Shareable across team/community
- Reusable as templates
- Queryable and scriptable
- Survives Blender crashes/corruption
- Can be generated/edited outside Blender

**Implementation:** TargetArmatureBlueprint.json + user_decisions.json

---

### Decision 3: Rigify as Universal Intermediate

**Rejected:** Custom metarig format  
**Accepted:** Rigify humanoid as standard proxy

**Rationale:**
- Already bundled with Blender (no dependencies)
- Well-documented and maintained
- Active community support
- Mixamo → Rigify retargeting is solved problem
- Can be scaled/customized while keeping structure
- Future-proof (Blender foundation maintains it)

**Implementation:** Rigify metarig scaled to target proportions via BONEY measurements

---

### Decision 4: Corrective Shapekeys for Sophbone Quality

**Rejected:** Preserving sophbones in final export (bone bloat)  
**Accepted:** Bake sophbone deformation → corrective shapekeys

**Rationale:**
- FBX supports blend shapes, not constraints/drivers
- Game engines have PSD (Pose Space Deformation) support
- Reduces bone count while preserving quality
- Industry-standard approach (AAA games use this)
- Modular (can delete shapekeys if not needed)

**Implementation:** 
1. Pose rig at key angles (0°, 45°, 90°, 135° rotations)
2. Capture deformed mesh as shapekey
3. Name shapekey with bone + angle metadata
4. Delete sophbone from skeleton
5. Export FBX with simplified skeleton + shapekeys

---

### Decision 5: Triage Before Processing

**Rejected:** Assume all rigs are processable  
**Accepted:** BONEY assesses viability before JEAGER proceeds

**Rationale:**
- Some rigs are too broken to salvage
- Manual rerig might be faster than JEAGER
- User needs upfront cost/benefit assessment
- Prevents wasted time on unsalvageable rigs

**Implementation:** Quality assessment in blueprint JSON with recommendations

---

## Next Steps & Priorities

### Immediate (Complete BONEY Foundation)

1. **Fix existing tree visualization issues** ✅ (Done in session)
   - Reparented tree structure
   - Descendant-based sorting
   - Double-space indentation

2. **Add proportion measurement to BONEY**
   - Measure key bone lengths (thigh, shin, spine, etc.)
   - Calculate deviations from Dave standard (needs definition)
   - Classify proportions (waifu/enderman/chibi/etc.)
   - Export to blueprint JSON

3. **Implement confidence scoring**
   - Add confidence % to all classifications
   - List evidence for each classification
   - Flag uncertain bones (confidence < 70%)

4. **Detect compensation vs sophbones**
   - Length ratio analysis
   - Weight influence check
   - Naming pattern matching
   - Classify separately: `2DELETE_compensation` vs `2KEEP_sophbone`

5. **Export TargetArmatureBlueprint JSON**
   - Structured format with all BONEY analysis
   - Include spatial data (positions, rotations, lengths)
   - Include classification evidence
   - Include proportion measurements

---

### Short Term (JEAGER UI Phase 1)

6. **Basic Blender addon structure**
   - Register operators, panels, properties
   - File I/O for JSON blueprints
   - Integration with BONEY crawler

7. **3D X-ray visualization**
   - Color-code bones by classification
   - Hover tooltip with bone metadata
   - Click to select, highlight in all views

8. **Decision panel UI**
   - Show flagged bones (uncertain classifications)
   - Display evidence for BONEY's suggestion
   - User decision buttons: Keep / Delete / Convert / Skip
   - Log decisions to user_decisions.json

9. **Hierarchical outliner view**
   - Tree view with inline metadata (length, weights, children)
   - Filter/search capabilities
   - Batch selection by pattern

---

### Medium Term (JEAGER Core Features)

10. **Weight heatmap visualization**
    - Show mesh colored by bone influence
    - Slider to select bone, preview its weights
    - Before/after deletion preview mode

11. **Proportion analysis UI**
    - Display measurements vs Dave standard
    - Visual representation of deviation (bar charts?)
    - Rigify scaling preview (show target proportions)

12. **Template system**
    - Load previous blueprint as starting point
    - Apply pattern-based decisions across models
    - Community template library (VRChat rigs, etc.)

13. **Rigify adapter generation**
    - Import Rigify metarig
    - Scale to target proportions (from BONEY data)
    - Generate constraints (Rigify → maniac rig)
    - Validate coverage (all KEEP bones have driver)

---

### Long Term (JEAGER Advanced)

14. **Parenting graph visualization**
    - Visual node graph of bone hierarchy
    - Drag-drop reparenting with validation
    - Compare to Rigify structure (overlay)

15. **Sophbone → Shapekey converter**
    - Automated pose library generation
    - Bake deformation to corrective shapekeys
    - Name shapekeys with metadata
    - Delete sophbones after conversion

16. **Pattern learning / ML assist**
    - Train on user corrections
    - Build confidence models from data
    - Detect rig types (Rigify/Auto-Rig Pro/VRChat patterns)

17. **Batch processing**
    - Process multiple models with same template
    - Parallel analysis, queue management
    - Comparative reports across model library

---

## Open Questions

### Question 1: Define "Dave" Standard
**What are the canonical measurements for standard human proportions?**

Options:
- A) Use Rigify default metarig measurements
- B) Use Mixamo rig as baseline
- C) Use anthropometric data (medical/ergonomic studies)
- D) Define custom standard based on most common community models

**Decision needed before:** Proportion deviation calculations

---

### Question 2: Confidence Threshold for Flagging
**What confidence % triggers human review?**

Considerations:
- Too low (50%) = floods user with obvious bones
- Too high (90%) = misses edge cases that need review
- Different thresholds per bone type? (controls vs deform vs sophbones)

**Suggested:** 70% general, 60% for sophbones (harder to detect)

---

### Question 3: Shapekey Baking Strategy
**How many pose angles? Which bones?**

Options:
- A) Key angles only: 0°, 90°, 180° (minimal, fast)
- B) Detailed: 0°, 45°, 90°, 135°, 180° per axis (thorough, slow)
- C) Adaptive: More samples for bones with non-linear deformation
- D) User-configurable: Quality vs speed slider

**Decision impacts:** Export size, baking time, deformation quality

---

### Question 4: Multi-Mesh Handling
**How to handle clothing/hair meshes with separate weights?**

Scenarios:
- Body mesh weighted to simplified skeleton
- Clothing mesh weighted to subset of bones (some might be deleted)
- Hair mesh weighted to physics bones (convert to shapekeys?)

**Approach:**
- A) Analyze body mesh only, ignore other meshes
- B) Aggregate weights across all meshes (current BONEY approach)
- C) Separate blueprints per mesh, merge at export

**Decision needed for:** Multi-mesh model exports (clothing sets)

---

### Question 5: Version Control Strategy
**How to handle rig updates/iterations?**

Use cases:
- Model author releases v2.0 with updated rig
- User tweaks classifications, wants to preserve for v2.0
- Team collaboration - merge decisions from multiple analysts

**Options:**
- A) JSON diffs (Git-friendly, manual merge)
- B) Custom merge tool (automatic conflict resolution)
- C) Blender scene metadata (lost if file corrupted)

**Decision impacts:** Team workflow, template reusability

---

## References & Resources

### Technical Documentation
- Blender 4.5 LTS Manual: https://docs.blender.org/manual/en/latest/
- Blender Python API: https://docs.blender.org/api/current/
- FBX SDK Documentation (Autodesk)
- Rigify Documentation: https://docs.blender.org/manual/en/latest/addons/rigging/rigify/

### Related Projects (Research)
- Auto-Rig Pro (Blender addon for auto-rigging)
- BlenRig (advanced character rigging system)
- Mixamo Auto-Rigger (web-based, reference for workflow)
- VRM Addon (VRChat model format, similar problem space)

### Community Resources
- Blender Artists Forum (rigging section)
- r/blender (community discussions)
- Stack Exchange - Blender (technical Q&A)

### Rafael's JEAGER Repository
- GitHub: https://github.com/Rafael-6fx/Jeager
- Structure.md - System architecture
- Target Rig Detection System Conceptualisation.md - Hound framework
- 2do.md - Current implementation status

---

## Session Artifacts

### Code Changes (This Session)
- Fixed tree comparison visualization in boney_crawler.py
- Implemented reparented tree structure (shows actual parent-child after deletion)
- Added descendant-based sorting (least complex branches first)
- Changed indentation to double-space for readability

### Key Files Referenced
- `boney_crawler.py` - Main crawler implementation
- `boney_rules.py` - Classification rules
- `overal plan.md` - MABA conceptual framework
- `BONEY_CRAWL_Widowmaker_Rig 2.0.py` - Output example

### Decisions Made
1. JEAGER is intelligence amplification, not complete automation
2. Human-in-the-loop is core design principle
3. JSON blueprints as source of truth
4. Rigify as universal intermediate format
5. Corrective shapekeys for sophbone quality preservation

---

## Meta Notes

**Session Quality:** High-energy, productive tangent that revealed fundamental architecture insights

**Rafael's State:** Deep work session, hit fog point - needed to step back and consolidate

**Value of Session:** Transformed understanding of JEAGER from "bone classification tool" to "structured analysis platform with institutional knowledge capture"

**Next Session Focus:** Define Dave standard, implement proportion measurement, export first blueprint JSON

---

**Document Status:** Living document - update as architecture evolves  
**Last Updated:** 2025-11-07  
**Next Review:** After BONEY proportion measurement implementation
