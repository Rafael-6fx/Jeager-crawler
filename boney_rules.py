# BONEY Classification Rules
# Format: Human-readable, syntax-highlighted, parsable
# Edit this file to customize bone classification behavior
########################################################################################
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
+++ PARSING ORDER - Controls classification priority +++++++++++++++++++++++++++++++++++
# some extra settings
PARSE_ORDER = mask, DELETE, KEEP
WEIGHT_THRESHOLD = 0.018
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++



########################################################################################
////////////////////////////////////////////////////////////////////////////////////////
/// MANUAL OVERRIDES - User-specific corrections per rig ///////////////////////////////
/// Supports wildcards: # = digit, * = any chars, ? = any single char /////////////////

/// DELETE_override (singular - does NOT cascade to children) /////////////////////////
# One bone name or pattern per line
# Children will be re-evaluated normally (keeps physbones if they match patterns)
foot ik l
foot ik r
hand ik l
hand ik r
Backpack
maxi
upperFaceRig
lowerFaceRig

/// DELETE_override_cascade (nuclear - deletes bone AND all children) //////////////////
# Use for bones where ALL descendants should be deleted (genital chains, etc.)
# Wildcards supported: bone_039# matches bone_0396, bone_0397, etc.
Widowmaker_Penis_IK2

/// KEEP_override (singular - does NOT cascade to children) ////////////////////////////
# One bone name per line
# nothing here, type something if you need to

/// KEEP_override_cascade (keeps entire bone chain) ////////////////////////////////////
# Use for physics chains where you want to keep the whole branch
# Example: HairRoot_01 (keeps all hair strand children)
/// IGNORE /////////////////////////////////////////////////////////////////////////////
# Vertex groups to ignore (not bones, just masking/metadata)
Rigidity
mask legs
mask long gloves
mask leather gloves
mask boots
Mask gloves
LegsVisible
ArmsVisible
////////////////////////////////////////////////////////////////////////////////////////



########################################################################################
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
||| MASK - Non-bone vertex groups (metadata, masking) ||||||||||||||||||||||||||||||||||
class mask, search: anywhere |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
# Vertex groups, not actual bones
mask
visible
rigidity
||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||



########################################################################################
========================================================================================
=== DELETE - Bones to remove from simplified rig =======================================
class controls, search: anywhere =======================================================
IK, FK, CTRL, Control, control, target, Target, pole, Pole, widget, WGT, helper, Helper,
OpenClose, Open, Close, open, close,

class blend, search: first =============================================================
ORG_, MCH_, ORG-, MCH-, DEF-org, BLEND, blend

class face, search: anywhere ===========================================================
lip, eye, brow, cheek, nose, ear, nostril, jaw, tongue, eyelid, squint, chin, forehead,
teeth, mouth, nasolabial, facial,

class ero, search: anywhere ============================================================
labia, clitoris, vagina, pussy, genital, anus, asshole, sphincter, penis, shaft, rectum,
balls, dick, foreskin, scrote, scrotum, testies, testicle, colon, strapon, rod
========================================================================================


########################################################################################
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
+++ KEEP - Bones to preserve in simplified rig +++++++++++++++++++++++++++++++++++++++++

class physbones, search: anywhere ++++++++++++++++++++++++++++++++++++++++++++++++++++++
dyn, phys, hairStrand, spring, jiggle, cloth, skirt, clothing, breast, butt

class structural, search: anywhere +++++++++++++++++++++++++++++++++++++++++++++++++++++
root, pelvis, spine, chest, torso, hips, ground, twist, bend

class deform, search: anywhere +++++++++++++++++++++++++++++++++++++++++++++++++++++++++
DEF, DEF-,
# This is implicit - any bone with use_deform=True that doesn't match above

++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
########################################################################################
# End of rules
