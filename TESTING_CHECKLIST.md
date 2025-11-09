# BONEY + JEAGER Testing Checklist

## Features Implemented This Session

### 1. ✅ Cascading Overrides
- **DELETE_override** - Singular (children re-evaluate)
- **DELETE_override_cascade** - Nuclear (deletes entire branch)
- **KEEP_override** - Singular
- **KEEP_override_cascade** - Keeps entire chain

### 2. ✅ Wildcard Pattern Matching
- `#` = single digit (0-9)
- `*` = any characters (greedy)
- `?` = any single character
- Examples:
  - `bone_#` matches `bone_1`, `bone_2`, `bone_9`
  - `*Twist` matches `rShldrTwist`, `lForearmTwist`
  - `hand_*_l` matches `hand_ik_l`, `hand_fk_l`

### 3. ✅ Tree Visualization Fixes
- Reparented tree structure (shows actual hierarchy after deletion)
- Descendant-based sorting (simplest branches first)
- Double-space indentation (better readability)
- Side-by-side comparisons (DISCOVERED vs PRUNED, TOTAL vs PRUNED)

### 4. ✅ JEAGER Constraint Mapper (Initial)
- UI with 3 armature dropdowns
- Test mode (simulation, no constraints)
- JSON export option
- Console logging

---

## Test Sequence

### Test 1: BONEY Cascading Overrides

**Setup:**
- Open Widowmaker rig in Blender
- Edit `boney_rules.py`:
  ```
  /// DELETE_override ///
  maxi
  upperFaceRig
  
  /// DELETE_override_cascade ///
  Penis_Base_Pel
  ```

**Run BONEY:**
- Check console output for cascading
- Verify hair bones (children of upperFaceRig) stay KEEP_physbones
- Verify genital bones (children of Penis_Base_Pel) become DELETE_override_cascade

**Expected Result:**
```
Applying cascade delete for override bones...
  Penis_child_01: 2KEEP_deform → 2DELETE_override_cascade (parent: Penis_Base_Pel)
  ...
  ✓ Cascaded DELETE to X child bones
```

**Check PRUNED tree:**
- Hair bones should appear as children of `head` (reparented)
- Face bones (maxi, upperFaceRig) should be gone
- Genital bones completely gone

---

### Test 2: Wildcard Patterns

**Setup:**
- Edit `boney_rules.py`:
  ```
  === DELETE ===
  class controls, search: anywhere
  *IK, *FK, *CTRL
  
  class numbered, search: anywhere
  bone_039#
  ```

**Run BONEY:**
- Check if `bone_0396`, `bone_0397`, etc. match
- Check if `foot_ik_l` matches `*IK` pattern

**Expected Result:**
- All `bone_039[0-9]` classified as DELETE
- All bones ending in IK/FK/CTRL classified as DELETE

---

### Test 3: JEAGER Constraint Mapper

**Setup:**
- Import Mixamo FBX (dancing animation)
- Have scaled Rigify metarig
- Have Widowmaker maniac rig

**Run JEAGER:**
```python
# In Blender script editor
# Load jeager_constraint_mapper.py
# Run script
```

**Expected:**
- Modal dialog appears
- Three dropdowns populate with armatures
- Select: Mixamo, Rigify, Widowmaker
- Enable "Test Run"
- Click OK

**Check Console:**
- Should show Mixamo → Rigify mapping
- Should show Rigify → Widowmaker mapping
- Should NOT create constraints (test mode)

**Re-run with Test Run OFF:**
- Should create constraints on Widowmaker rig
- Play Mixamo animation
- Widowmaker should move!

---

### Test 4: Full Animation Pipeline

**The dream scenario:**

1. Mixamo FBX imported
2. Rigify scaled to model
3. JEAGER maps constraints
4. Play animation
5. **Widowmaker dances!**

**If it works:**
- 🎉 JEAGER proof of concept complete!
- Export to WE with sophbones as physics
- Or export to Unreal with sophbones as shapekeys

**If it doesn't work:**
- Check constraint targets (correct bones?)
- Check coordinate spaces (World vs Local?)
- Check influence (constraint enabled?)
- Debug one bone at a time

---

## Known Issues to Watch For

### Issue 1: Hair Parenting
- Hair bones parent to face controls (maxi, upperFaceRig)
- Face controls get deleted
- Hair should reparent to `head`
- **Verify in COMPARISON 2** tree

### Issue 2: Foot IK Naming
- `foot ik l` has "IK" in name
- Pattern matcher might classify as control
- Override needed (singular, not cascade)
- Children (toes) should stay KEEP

### Issue 3: Proportion Mismatch
- Widowmaker is waifu/enderman (long legs)
- Rigify scaling must match
- Hand-to-knee reach will fail if not scaled
- **Visual check in screenshot already done ✅**

### Issue 4: Mixamo → Rigify Bone Name Mismatch
- Mixamo uses `mixamorig:` prefix
- Rigify uses standard names
- Constraint mapper has hardcoded mapping
- May need adjustment for your specific Rigify generation

---

## Success Criteria

### BONEY Success:
- ✅ Cascading works (face controls delete, hair stays)
- ✅ Wildcards work (`bone_039#` matches 4 bones)
- ✅ Tree shows correct reparenting (hair → head)
- ✅ Console output is clear and helpful

### JEAGER Success:
- ✅ UI appears and populates
- ✅ Test mode runs without errors
- ✅ Mappings look sensible (console output)
- ✅ Live mode creates constraints
- ✅ Animation plays and mesh deforms

### Pipeline Success:
- 🎯 **Mixamo animation plays on Widowmaker model**
- 🎯 Deformation looks good (no broken joints)
- 🎯 Export to WE works (with physics bones)
- 🎯 Workflow is repeatable (can add more Mixamo anims)

---

## Next Steps After Testing

**If tests pass:**
1. Document the workflow (step-by-step)
2. Refine constraint mapper (better bone matching)
3. Add BONEY JSON export (for JEAGER integration)
4. Build validation tools (proportion checking)

**If tests fail:**
1. Debug specific failure point
2. Adjust algorithm
3. Re-test
4. Iterate

---

**LET'S GO TEST IT! 🚀**

Run BONEY first (with updated rules), verify cascading and wildcards work.
Then we'll tackle JEAGER constraint mapper!
