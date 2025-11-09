================================================================================
BONEY CRAWLER + CLASSIFIER REPORT
================================================================================
Armature: Widowmaker_Rig
Body Mesh: Widowmaker_Body
Weight Threshold: 0.015

SUMMARY
--------------------------------------------------------------------------------
Total Vertex Groups Analyzed: 192
  Crawled Successfully: 186
  Skipped (Low Weight): 3
  Ignored (Rules): 3
  No Bone Match: 0
  Errors: 0

Total Unique Bones Found: 328
Total Bones in Armature: 328

CLASSIFICATION BREAKDOWN
--------------------------------------------------------------------------------
DELETE CANDIDATES:
  2DELETE_blend: 9 bones
  2DELETE_controls: 36 bones
  2DELETE_ero: 20 bones
  2DELETE_face: 111 bones
  2DELETE_override: 5 bones
  TOTAL DELETE: 181 bones

KEEP:
  2KEEP_deform: 114 bones
  2KEEP_physbones: 4 bones
  2KEEP_structural: 29 bones
  TOTAL KEEP: 147 bones

TARGET: 150 bones
CURRENT KEEP: 147 bones
UNDER BY: 3 bones ✓

DETAILED BONE LIST BY CLASSIFICATION
--------------------------------------------------------------------------------

--- 2DELETE_blend (9 bones) ---
  ✓ MCH-pivot                  → MCH-spine.002
  ✓ MCH-spine                  → MCH-spine.001
  ✓ MCH-spine.001              → Torso
  ✓ MCH-spine.002              → Torso
  ✓ MCH-spine.003              → MCH-spine.002
  ✓ MCH-spine.004              → MCH-spine.003
  ✓ MCH-tongue.001             → maxi
  ✓ MCH-tongue.002             → maxi
  ✓ MCH-tongue.003             → maxi

--- 2DELETE_controls (36 bones) ---
  ✓ Anus_control               → DEF-spine
  ✓ ArmIK1.L                   → Shoulder.L
  ✓ ArmIK1.L.001               → ArmIK1.L
  ✓ ArmIK1.R                   → Shoulder.R
  ✓ ArmIK1.R.001               → ArmIK1.R
  ✓ ArmIK2.L                   → Elbow.L
  ✓ ArmIK2.R                   → Elbow.R
  ✓ Breath_control             → Chest
  ✓ ElbowIK.L                  → Root
  ✓ ElbowIK.R                  → Root
  ✓ Elbow_control.L            → Elbow.L
  ✓ Elbow_control.R            → Elbow.R
  ✓ FootIK.L                   → Root
  ✓ FootIK.R                   → Root
  ✓ HandIK.L                   → Root
  ✓ HandIK.R                   → Root
  ✓ Head_control               → Root
  ✓ KneeIK.L                   → Root
  ✓ KneeIK.R                   → Root
  ✓ Knee_control.L             → Knee.L
  ✓ Knee_control.R             → Knee.R
  ✓ NeckControl                → chestUpper
  ✓ ShinIK.L                   → Knee.L
  ✓ ShinIK.R                   → Knee.R
  ✓ ToeIK.L                    → FootIK.L
  ✓ ToeIK.R                    → FootIK.R
  ✓ Viewtarget                 → Root
  ✓ Viewtarget.L               → Viewtarget
  ✓ Viewtarget.R               → Viewtarget
  ○ Widowmaker_Penis_IK1       → Penis_Base_Pel
  ○ Widowmaker_Penis_IK2       [ROOT]
  ○ Widowmaker_Penis_IK3       [ROOT]
  ✓ mouth_ctrl                 → head
  ✓ mouth_low_ctrl             → maxi
  ✓ mouth_up_ctrl              → upperFaceRig
  ✓ tongue_control             → maxi

--- 2DELETE_ero (20 bones) ---
  ✓ Anus_Open                  → Anus_control
  ✓ Balls                      → Penis_Base_Pel
  ✓ Balls 2                    → Balls
  ✓ Foreskin                   → Shaft 5
  ✓ Rod                        → Shaft 1
  ✓ Shaft 1                    → Penis_Base_Pel
  ✓ Shaft 2                    → Shaft 1
  ✓ Shaft 3                    → Shaft 2
  ✓ Shaft 4                    → Shaft 3
  ✓ Shaft 5                    → Shaft 4
  ✓ Strapon_Ball_L             → Strapon_Bone_1
  ✓ Strapon_Ball_R             → Strapon_Bone_1
  ✓ Strapon_Bone_1             → tweak_spine
  ✓ Strapon_Bone_2             → Strapon_Bone_1
  ✓ Strapon_Bone_3             → Strapon_Bone_2
  ✓ Strapon_Bone_4             → Strapon_Bone_3
  ✓ Strapon_Bone_5             → Strapon_Bone_4
  ✓ Vagina_bone_1              → DEF-spine
  ✓ Vagina_bone_2              → DEF-spine
  ✓ Vagina_open                → Vagina_bone_1

--- 2DELETE_face (111 bones) ---
  ✓ Blink                      → head
  ✓ BrowInner.L                → upperFaceRig
  ✓ BrowInner.R                → upperFaceRig
  ✓ BrowMid.L                  → upperFaceRig
  ✓ BrowMid.R                  → upperFaceRig
  ✓ BrowOuter.L                → upperFaceRig
  ✓ BrowOuter.L.001            → upperFaceRig
  ✓ BrowOuter.R                → upperFaceRig
  ✓ BrowOuter.R.001            → upperFaceRig
  ✓ CenterBrow                 → upperFaceRig
  ✓ CheekLower.L               → upperFaceRig
  ✓ CheekLower.R               → upperFaceRig
  ✓ CheekUpper.L               → upperFaceRig
  ✓ CheekUpper.R               → upperFaceRig
  ✓ Chin                       → lowerFaceRig
  ✓ Ear.L                      → head
  ✓ Ear.R                      → head
  ✓ Eye.L                      → head
  ✓ Eye.L.001                  → upperFaceRig
  ✓ Eye.R                      → head
  ✓ Eye.R.001                  → upperFaceRig
  ✓ EyelidInner.L              → upperFaceRig
  ✓ EyelidInner.L.001          → upperFaceRig
  ✓ EyelidInner.R              → upperFaceRig
  ✓ EyelidInner.R.001          → upperFaceRig
  ✓ EyelidLower.L              → upperFaceRig
  ✓ EyelidLower.L.001          → upperFaceRig
  ✓ EyelidLower.R              → upperFaceRig
  ✓ EyelidLower.R.001          → upperFaceRig
  ✓ EyelidLowerInner.L         → upperFaceRig
  ✓ EyelidLowerInner.L.001     → upperFaceRig
  ✓ EyelidLowerInner.R         → upperFaceRig
  ✓ EyelidLowerInner.R.001     → upperFaceRig
  ✓ EyelidLowerOuter.L         → upperFaceRig
  ✓ EyelidLowerOuter.L.001     → upperFaceRig
  ✓ EyelidLowerOuter.R         → upperFaceRig
  ✓ EyelidLowerOuter.R.001     → upperFaceRig
  ✓ EyelidOuter.L              → upperFaceRig
  ✓ EyelidOuter.L.001          → upperFaceRig
  ✓ EyelidOuter.R              → upperFaceRig
  ✓ EyelidOuter.R.001          → upperFaceRig
  ✓ EyelidUpper.L              → upperFaceRig
  ✓ EyelidUpper.L.001          → upperFaceRig
  ✓ EyelidUpper.R              → upperFaceRig
  ✓ EyelidUpper.R.001          → upperFaceRig
  ✓ EyelidUpperInner.L         → upperFaceRig
  ✓ EyelidUpperInner.L.001     → upperFaceRig
  ✓ EyelidUpperInner.R         → upperFaceRig
  ✓ EyelidUpperInner.R.001     → upperFaceRig
  ✓ EyelidUpperOuter.L         → upperFaceRig
  ✓ EyelidUpperOuter.L.001     → upperFaceRig
  ✓ EyelidUpperOuter.R         → upperFaceRig
  ✓ EyelidUpperOuter.R.001     → upperFaceRig
  ✓ JawClench.L                → upperFaceRig
  ✓ JawClench.L.001            → upperFaceRig
  ✓ JawClench.L.002            → upperFaceRig
  ✓ JawClench.L.003            → upperFaceRig
  ✓ JawClench.R                → upperFaceRig
  ✓ JawClench.R.001            → upperFaceRig
  ✓ JawClench.R.002            → upperFaceRig
  ✓ JawClench.R.003            → upperFaceRig
  ✓ LipCorner.L                → upperFaceRig
  ✓ LipCorner.R                → upperFaceRig
  ✓ LipLowerInner.L            → lowerFaceRig
  ✓ LipLowerInner.R            → lowerFaceRig
  ✓ LipLowerMiddle             → lowerFaceRig
  ✓ LipLowerOuter.L            → lowerFaceRig
  ✓ LipLowerOuter.R            → lowerFaceRig
  ✓ LipNasolabialCrease.L      → upperFaceRig
  ✓ LipNasolabialCrease.R      → upperFaceRig
  ✓ LipUpperInner.L            → upperFaceRig
  ✓ LipUpperInner.R            → upperFaceRig
  ✓ LipUpperMiddle             → upperFaceRig
  ✓ LipUpperOuter.L            → upperFaceRig
  ✓ LipUpperOuter.R            → upperFaceRig
  ✓ NasolabialLower.L          → lowerFaceRig
  ✓ NasolabialLower.R          → lowerFaceRig
  ✓ NasolabialMouthCorner.L    → upperFaceRig
  ✓ NasolabialMouthCorner.R    → upperFaceRig
  ✓ NasolabialUpper.L          → upperFaceRig
  ✓ NasolabialUpper.R          → upperFaceRig
  ✓ Nose                       → upperFaceRig
  ✓ Nostril.L                  → upperFaceRig
  ✓ Nostril.R                  → upperFaceRig
  ✓ SquintInner.L              → upperFaceRig
  ✓ SquintInner.R              → upperFaceRig
  ✓ lForearmBend               → ArmIK2.L
  ✓ lForearmBendForArmor1      → lForearmBend
  ✓ lForearmBendForArmor2      → lForearmBend
  ✓ lForearmTwist              → ArmIK2.L
  ✓ lowerTeeth                 → maxi
  ✓ mouth_corner.L             → upperFaceRig
  ✓ mouth_corner.R             → upperFaceRig
  ✓ mouth_corner_copy_maxi.L   → upperFaceRig
  ✓ mouth_corner_copy_maxi.R   → upperFaceRig
  ✓ mouth_corner_low.L         → lowerFaceRig
  ✓ mouth_corner_low.R         → lowerFaceRig
  ✓ rForearmBend               → ArmIK2.R
  ✓ rForearmBendForArmor1      → rForearmBend
  ✓ rForearmBendForArmor2      → rForearmBend
  ✓ rForearmTwist              → ArmIK2.R
  ✓ tongue01                   → maxi
  ✓ tongue011                  → tongue022
  ✓ tongue02                   → MCH-tongue.003
  ✓ tongue022                  → tongue033
  ✓ tongue03                   → MCH-tongue.002
  ✓ tongue033                  → tongue044
  ✓ tongue04                   → MCH-tongue.001
  ✓ tongue044                  → tongue_5
  ✓ tongue_5                   → tongue_control
  ✓ upperTeeth                 → head

--- 2DELETE_override (5 bones) ---
  ✓ Penis_Base_Pel             → DEF-spine
  ✓ bone_0396                  → upperFaceRig
  ✓ bone_0397                  → upperFaceRig
  ✓ bone_0398                  → upperFaceRig
  ✓ bone_0399                  → upperFaceRig

--- 2KEEP_deform (114 bones) ---
  ✓ Backpack                   → tweak_spine.004
  ✓ BigToe.L                   → ToeIK.L
  ✓ BigToe.R                   → ToeIK.R
  ✓ BigToe_2.L                 → BigToe.L
  ✓ BigToe_2.R                 → BigToe.R
  ✓ Carpal1.L                  → lHand
  ✓ Carpal1.R                  → rHand
  ✓ Carpal2.L                  → lHand
  ✓ Carpal2.R                  → rHand
  ✓ Carpal3.L                  → lHand
  ✓ Carpal3.R                  → rHand
  ✓ Carpal4.L                  → lHand
  ✓ Carpal4.R                  → rHand
  ✓ Elbow.L                    → ArmIK1.L
  ✓ Elbow.R                    → ArmIK1.R
  ✓ HairFront1                 → upperFaceRig
  ✓ HairFront2                 → HairFront1
  ✓ HairFront3                 → upperFaceRig
  ✓ HairFront4                 → upperFaceRig
  ✓ HairFront5                 → HairFront4
  ✓ HairFront6                 → upperFaceRig
  ✓ Hand_OpenClose.L           → HandIK.L
  ✓ Hand_OpenClose.R           → HandIK.R
  ✓ Index1.L                   → Carpal1.L
  ✓ Index1.R                   → Carpal1.R
  ✓ Index2.L                   → Index1.L
  ✓ Index2.R                   → Index1.R
  ✓ Index3.L                   → Index2.L
  ✓ Index3.R                   → Index2.R
  ✓ Knee.L                     → ThighBend.L.001
  ✓ Knee.R                     → ThighBend.R.001
  ✓ Mid1.L                     → Carpal2.L
  ✓ Mid1.R                     → Carpal2.R
  ✓ Mid2.L                     → Mid1.L
  ✓ Mid2.R                     → Mid1.R
  ✓ Mid3.L                     → Mid2.L
  ✓ Mid3.R                     → Mid2.R
  ✓ Pinky1.L                   → Carpal4.L
  ✓ Pinky1.R                   → Carpal4.R
  ✓ Pinky2.L                   → Pinky1.L
  ✓ Pinky2.R                   → Pinky1.R
  ✓ Pinky3.L                   → Pinky2.L
  ✓ Pinky3.R                   → Pinky2.R
  ✓ Ring1.L                    → Carpal3.L
  ✓ Ring1.R                    → Carpal3.R
  ✓ Ring2.L                    → Ring1.L
  ✓ Ring2.R                    → Ring1.R
  ✓ Ring3.L                    → Ring2.L
  ✓ Ring3.R                    → Ring2.R
  ✓ Rocket                     → lForearmBend
  ✓ Shoulder.L                 → chestUpper
  ✓ Shoulder.R                 → chestUpper
  ✓ SmallToe1.L                → ToeIK.L
  ✓ SmallToe1.R                → ToeIK.R
  ✓ SmallToe1_2.L              → SmallToe1.L
  ✓ SmallToe1_2.R              → SmallToe1.R
  ✓ SmallToe2.L                → ToeIK.L
  ✓ SmallToe2.R                → ToeIK.R
  ✓ SmallToe2_2.L              → SmallToe2.L
  ✓ SmallToe2_2.R              → SmallToe2.R
  ✓ SmallToe3.L                → ToeIK.L
  ✓ SmallToe3.R                → ToeIK.R
  ✓ SmallToe3_2.L              → SmallToe3.L
  ✓ SmallToe3_2.R              → SmallToe3.R
  ✓ SmallToe4.L                → ToeIK.L
  ✓ SmallToe4.R                → ToeIK.R
  ✓ SmallToe4_2.L              → SmallToe4.L
  ✓ SmallToe4_2.R              → SmallToe4.R
  ✓ Thumb1.L                   → lHand
  ✓ Thumb1.R                   → rHand
  ✓ Thumb2.L                   → Thumb1.L
  ✓ Thumb2.R                   → Thumb1.R
  ✓ Thumb3.L                   → Thumb2.L
  ✓ Thumb3.R                   → Thumb2.R
  ✓ WidowClassicHair1          → upperFaceRig
  ✓ WidowClassicHair2          → WidowClassicHair1
  ✓ WidowClassicHair3          → WidowClassicHair2
  ✓ WidowClassicHair4          → WidowClassicHair3
  ✓ WidowClassicHair5          → WidowClassicHair4
  ✓ WidowPonytailHair1         → upperFaceRig
  ✓ WidowPonytailHair2         → WidowPonytailHair1
  ✓ WidowPonytailHair3         → WidowPonytailHair2
  ✓ WidowPonytailHair4         → WidowPonytailHair3
  ✓ WidowPonytailHair5         → upperFaceRig
  ✓ abdomenLower               → DEF-spine
  ✓ abdomenUpper               → abdomenLower
  ✓ head                       → neckUpper
  ✓ lFoot                      → ToeIK.L
  ✓ lHand                      → ArmIK2.L
  ✓ lMetatarsals               → lFoot
  ✓ lShin                      → ShinIK.L
  ✓ lShinForArmor1             → lShin
  ✓ lShinForArmor2             → lShin
  ✓ lShoulder1                 → lShldrBend
  ✓ lShoulder2                 → rShoulder1
  ✓ lToe                       → ToeIK.L
  ✓ lWing1                     → Backpack
  ✓ lWing2                     → Backpack
  ✓ lowerFaceRig               → maxi
  ✓ maxi                       → head
  ✓ neckLower                  → chestUpper
  ✓ neckUpper                  → neckLower
  ✓ rFoot                      → ToeIK.R
  ✓ rHand                      → ArmIK2.R
  ✓ rMetatarsals               → rFoot
  ✓ rShin                      → ShinIK.R
  ✓ rShinForArmor1             → rShin
  ✓ rShinForArmor2             → rShin
  ✓ rShoulder1                 → rShldrBend
  ✓ rShoulder2                 → lShoulder1
  ✓ rToe                       → ToeIK.R
  ✓ rWing1                     → Backpack
  ✓ rWing2                     → Backpack
  ✓ upperFaceRig               → head

--- 2KEEP_physbones (4 bones) ---
  ✓ Breast.L                   → chestLower
  ✓ Breast.R                   → chestLower
  ✓ Butt.L                     → DEF-spine
  ✓ Butt.R                     → DEF-spine

--- 2KEEP_structural (29 bones) ---
  ✓ Chest                      → Torso
  ✓ DEF-spine                  → Torso
  ✓ Hips                       → Torso
  ✓ Root                       [ROOT]
  ✓ ThighBend.L.001            → DEF-spine
  ✓ ThighBend.L.002            → ThighBend.L.001
  ✓ ThighBend.R.001            → DEF-spine
  ✓ ThighBend.R.002            → ThighBend.R.001
  ✓ Torso                      → Root
  ✓ chestLower                 → abdomenUpper
  ✓ chestUpper                 → chestLower
  ✓ lShldrBend                 → ArmIK1.L
  ✓ lShldrTwist                → ArmIK1.L
  ✓ lShldrTwistForArmor        → lShldrTwist
  ✓ lThighBend                 → ThighBend.L.001
  ✓ lThighTwist                → ThighBend.L.001
  ✓ lThighTwistForArmor        → lThighTwist
  ✓ pelvis                     → DEF-spine
  ✓ rShldrBend                 → ArmIK1.R
  ✓ rShldrTwist                → ArmIK1.R
  ✓ rShldrTwistForArmor        → rShldrTwist
  ✓ rThighBend                 → ThighBend.R.001
  ✓ rThighTwist                → ThighBend.R.001
  ✓ rThighTwistForArmor        → rThighTwist
  ✓ tweak_spine                → MCH-spine
  ✓ tweak_spine.001            → MCH-spine
  ✓ tweak_spine.002            → MCH-pivot
  ✓ tweak_spine.003            → MCH-spine.003
  ✓ tweak_spine.004            → MCH-spine.004

================================================================================
TREE COMPARISON 1: DISCOVERED vs PRUNED
================================================================================

DISCOVERED (crawled)                              | PRUNED (KEEP only)
--------------------------------------------------+--------------------------------------------------
○ Widowmaker_Penis_IK2                            | ✓ Elbow.L
○ Widowmaker_Penis_IK3                            | ✓ Elbow.R
✓ Root                                            | ✓ Hand_OpenClose.L
  ✓ ElbowIK.L                                     | ✓ Hand_OpenClose.R
  ✓ ElbowIK.R                                     | ✓ lToe
  ✓ Head_control                                  | ✓ Rocket
  ✓ KneeIK.L                                      | ✓ rToe
  ✓ KneeIK.R                                      | ✓ tweak_spine
  ✓ HandIK.L                                      | ✓ tweak_spine.001
    ✓ Hand_OpenClose.L                            | ✓ tweak_spine.002
  ✓ HandIK.R                                      | ✓ tweak_spine.003
    ✓ Hand_OpenClose.R                            | ✓ BigToe.L
  ✓ Viewtarget                                    |   ✓ BigToe_2.L
    ✓ Viewtarget.L                                | ✓ BigToe.R
    ✓ Viewtarget.R                                |   ✓ BigToe_2.R
  ✓ FootIK.L                                      | ✓ lFoot
    ✓ ToeIK.L                                     |   ✓ lMetatarsals
      ✓ lToe                                      | ✓ lShldrTwist
      ✓ BigToe.L                                  |   ✓ lShldrTwistForArmor
        ✓ BigToe_2.L                              | ✓ rFoot
      ✓ lFoot                                     |   ✓ rMetatarsals
        ✓ lMetatarsals                            | ✓ rShldrTwist
      ✓ SmallToe1.L                               |   ✓ rShldrTwistForArmor
        ✓ SmallToe1_2.L                           | ✓ SmallToe1.L
      ✓ SmallToe2.L                               |   ✓ SmallToe1_2.L
        ✓ SmallToe2_2.L                           | ✓ SmallToe1.R
      ✓ SmallToe3.L                               |   ✓ SmallToe1_2.R
        ✓ SmallToe3_2.L                           | ✓ SmallToe2.L
      ✓ SmallToe4.L                               |   ✓ SmallToe2_2.L
        ✓ SmallToe4_2.L                           | ✓ SmallToe2.R
  ✓ FootIK.R                                      |   ✓ SmallToe2_2.R
    ✓ ToeIK.R                                     | ✓ SmallToe3.L
      ✓ rToe                                      |   ✓ SmallToe3_2.L
      ✓ BigToe.R                                  | ✓ SmallToe3.R
        ✓ BigToe_2.R                              |   ✓ SmallToe3_2.R
      ✓ rFoot                                     | ✓ SmallToe4.L
        ✓ rMetatarsals                            |   ✓ SmallToe4_2.L
      ✓ SmallToe1.R                               | ✓ SmallToe4.R
        ✓ SmallToe1_2.R                           |   ✓ SmallToe4_2.R
      ✓ SmallToe2.R                               | ✓ lShin
        ✓ SmallToe2_2.R                           |   ✓ lShinForArmor1
      ✓ SmallToe3.R                               |   ✓ lShinForArmor2
        ✓ SmallToe3_2.R                           | ✓ lShldrBend
      ✓ SmallToe4.R                               |   ✓ lShoulder1
        ✓ SmallToe4_2.R                           |     ✓ rShoulder2
  ✓ Torso                                         | ✓ rShin
    ✓ Hips                                        |   ✓ rShinForArmor1
    ✓ Chest                                       |   ✓ rShinForArmor2
      ✓ Breath_control                            | ✓ rShldrBend
    ✓ MCH-spine.001                               |   ✓ rShoulder1
      ✓ MCH-spine                                 |     ✓ lShoulder2
        ✓ tweak_spine.001                         | ✓ tweak_spine.004
        ✓ tweak_spine                             |   ✓ Backpack
          ✓ Strapon_Bone_1                        |     ✓ lWing1
            ✓ Strapon_Ball_L                      |     ✓ lWing2
            ✓ Strapon_Ball_R                      |     ✓ rWing1
            ✓ Strapon_Bone_2                      |     ✓ rWing2
              ✓ Strapon_Bone_3                    | ✓ lHand
                ✓ Strapon_Bone_4                  |   ✓ Thumb1.L
                  ✓ Strapon_Bone_5                |     ✓ Thumb2.L
    ✓ MCH-spine.002                               |       ✓ Thumb3.L
      ✓ MCH-pivot                                 |   ✓ Carpal1.L
        ✓ tweak_spine.002                         |     ✓ Index1.L
      ✓ MCH-spine.003                             |       ✓ Index2.L
        ✓ tweak_spine.003                         |         ✓ Index3.L
        ✓ MCH-spine.004                           |   ✓ Carpal2.L
          ✓ tweak_spine.004                       |     ✓ Mid1.L
            ✓ Backpack                            |       ✓ Mid2.L
              ✓ lWing1                            |         ✓ Mid3.L
              ✓ lWing2                            |   ✓ Carpal3.L
              ✓ rWing1                            |     ✓ Ring1.L
              ✓ rWing2                            |       ✓ Ring2.L
    ✓ DEF-spine                                   |         ✓ Ring3.L
      ✓ Butt.L                                    |   ✓ Carpal4.L
      ✓ Butt.R                                    |     ✓ Pinky1.L
      ✓ pelvis                                    |       ✓ Pinky2.L
      ✓ Vagina_bone_2                             |         ✓ Pinky3.L
      ✓ Anus_control                              | ✓ rHand
        ✓ Anus_Open                               |   ✓ Thumb1.R
      ✓ Vagina_bone_1                             |     ✓ Thumb2.R
        ✓ Vagina_open                             |       ✓ Thumb3.R
      ✓ Penis_Base_Pel                            |   ✓ Carpal1.R
        ○ Widowmaker_Penis_IK1                    |     ✓ Index1.R
        ✓ Balls                                   |       ✓ Index2.R
          ✓ Balls 2                               |         ✓ Index3.R
        ✓ Shaft 1                                 |   ✓ Carpal2.R
          ✓ Rod                                   |     ✓ Mid1.R
          ✓ Shaft 2                               |       ✓ Mid2.R
            ✓ Shaft 3                             |         ✓ Mid3.R
              ✓ Shaft 4                           |   ✓ Carpal3.R
                ✓ Shaft 5                         |     ✓ Ring1.R
                  ✓ Foreskin                      |       ✓ Ring2.R
      ✓ ThighBend.L.001                           |         ✓ Ring3.R
        ✓ lThighBend                              |   ✓ Carpal4.R
        ✓ ThighBend.L.002                         |     ✓ Pinky1.R
        ✓ lThighTwist                             |       ✓ Pinky2.R
          ✓ lThighTwistForArmor                   |         ✓ Pinky3.R
        ✓ Knee.L                                  | ✓ Root
          ✓ Knee_control.L                        |   ✓ Torso
          ✓ ShinIK.L                              |     ✓ Chest
            ✓ lShin                               |     ✓ Hips
              ✓ lShinForArmor1                    |     ✓ DEF-spine
              ✓ lShinForArmor2                    |       ✓ Butt.L
      ✓ ThighBend.R.001                           |       ✓ Butt.R
        ✓ rThighBend                              |       ✓ pelvis
        ✓ ThighBend.R.002                         |       ✓ ThighBend.L.001
        ✓ rThighTwist                             |         ✓ Knee.L
          ✓ rThighTwistForArmor                   |         ✓ lThighBend
        ✓ Knee.R                                  |         ✓ ThighBend.L.002
          ✓ Knee_control.R                        |         ✓ lThighTwist
          ✓ ShinIK.R                              |           ✓ lThighTwistForArmor
            ✓ rShin                               |       ✓ ThighBend.R.001
              ✓ rShinForArmor1                    |         ✓ Knee.R
              ✓ rShinForArmor2                    |         ✓ rThighBend
      ✓ abdomenLower                              |         ✓ ThighBend.R.002
        ✓ abdomenUpper                            |         ✓ rThighTwist
          ✓ chestLower                            |           ✓ rThighTwistForArmor
            ✓ Breast.L                            |       ✓ abdomenLower
            ✓ Breast.R                            |         ✓ abdomenUpper
            ✓ chestUpper                          |           ✓ chestLower
              ✓ NeckControl                       |             ✓ Breast.L
              ✓ Shoulder.R                        |             ✓ Breast.R
                ✓ ArmIK1.R                        |             ✓ chestUpper
                  ✓ ArmIK1.R.001                  |               ✓ Shoulder.L
                  ✓ rShldrTwist                   |               ✓ Shoulder.R
                    ✓ rShldrTwistForArmor         |               ✓ neckLower
                  ✓ rShldrBend                    |                 ✓ neckUpper
                    ✓ rShoulder1                  |                   ✓ head
                      ✓ lShoulder2                |                     ✓ maxi
                  ✓ Elbow.R                       |                       ✓ lowerFaceRig
                    ✓ Elbow_control.R             |                     ✓ upperFaceRig
                    ✓ ArmIK2.R                    |                       ✓ HairFront3
                      ✓ rForearmTwist             |                       ✓ HairFront6
                      ✓ rForearmBend              |                       ✓ WidowPonytailHair5
                        ✓ rForearmBendForArmor1   |                       ✓ HairFront1
                        ✓ rForearmBendForArmor2   |                         ✓ HairFront2
                      ✓ rHand                     |                       ✓ HairFront4
                        ✓ Thumb1.R                |                         ✓ HairFront5
                          ✓ Thumb2.R              |                       ✓ WidowPonytailHair1
                            ✓ Thumb3.R            |                         ✓ WidowPonytailHair2
                        ✓ Carpal1.R               |                           ✓ WidowPonytailHair3
                          ✓ Index1.R              |                             ✓ WidowPonytailHair4
                            ✓ Index2.R            |                       ✓ WidowClassicHair1
                              ✓ Index3.R          |                         ✓ WidowClassicHair2
                        ✓ Carpal2.R               |                           ✓ WidowClassicHair3
                          ✓ Mid1.R                |                             ✓ WidowClassicHair4
                            ✓ Mid2.R              |                               ✓ WidowClassicHair5
                              ✓ Mid3.R            |
                        ✓ Carpal3.R               |
                          ✓ Ring1.R               |
                            ✓ Ring2.R             |
                              ✓ Ring3.R           |
                        ✓ Carpal4.R               |
                          ✓ Pinky1.R              |
                            ✓ Pinky2.R            |
                              ✓ Pinky3.R          |
              ✓ Shoulder.L                        |
                ✓ ArmIK1.L                        |
                  ✓ ArmIK1.L.001                  |
                  ✓ lShldrTwist                   |
                    ✓ lShldrTwistForArmor         |
                  ✓ lShldrBend                    |
                    ✓ lShoulder1                  |
                      ✓ rShoulder2                |
                  ✓ Elbow.L                       |
                    ✓ Elbow_control.L             |
                    ✓ ArmIK2.L                    |
                      ✓ lForearmTwist             |
                      ✓ lForearmBend              |
                        ✓ lForearmBendForArmor1   |
                        ✓ lForearmBendForArmor2   |
                        ✓ Rocket                  |
                      ✓ lHand                     |
                        ✓ Thumb1.L                |
                          ✓ Thumb2.L              |
                            ✓ Thumb3.L            |
                        ✓ Carpal1.L               |
                          ✓ Index1.L              |
                            ✓ Index2.L            |
                              ✓ Index3.L          |
                        ✓ Carpal2.L               |
                          ✓ Mid1.L                |
                            ✓ Mid2.L              |
                              ✓ Mid3.L            |
                        ✓ Carpal3.L               |
                          ✓ Ring1.L               |
                            ✓ Ring2.L             |
                              ✓ Ring3.L           |
                        ✓ Carpal4.L               |
                          ✓ Pinky1.L              |
                            ✓ Pinky2.L            |
                              ✓ Pinky3.L          |
              ✓ neckLower                         |
                ✓ neckUpper                       |
                  ✓ head                          |
                    ✓ Blink                       |
                    ✓ Ear.L                       |
                    ✓ Ear.R                       |
                    ✓ Eye.L                       |
                    ✓ Eye.R                       |
                    ✓ mouth_ctrl                  |
                    ✓ upperTeeth                  |
                    ✓ maxi                        |
                      ✓ lowerTeeth                |
                      ✓ mouth_low_ctrl            |
                      ✓ tongue01                  |
                      ✓ MCH-tongue.001            |
                        ✓ tongue04                |
                      ✓ MCH-tongue.002            |
                        ✓ tongue03                |
                      ✓ MCH-tongue.003            |
                        ✓ tongue02                |
                      ✓ tongue_control            |
                        ✓ tongue_5                |
                          ✓ tongue044             |
                            ✓ tongue033           |
                              ✓ tongue022         |
                                ✓ tongue011       |
                      ✓ lowerFaceRig              |
                        ✓ Chin                    |
                        ✓ LipLowerInner.L         |
                        ✓ LipLowerInner.R         |
                        ✓ LipLowerMiddle          |
                        ✓ LipLowerOuter.L         |
                        ✓ LipLowerOuter.R         |
                        ✓ mouth_corner_low.L      |
                        ✓ mouth_corner_low.R      |
                        ✓ NasolabialLower.L       |
                        ✓ NasolabialLower.R       |
                    ✓ upperFaceRig                |
                      ✓ bone_0396                 |
                      ✓ bone_0397                 |
                      ✓ bone_0398                 |
                      ✓ bone_0399                 |
                      ✓ BrowInner.L               |
                      ✓ BrowInner.R               |
                      ✓ BrowMid.L                 |
                      ✓ BrowMid.R                 |
                      ✓ BrowOuter.L               |
                      ✓ BrowOuter.L.001           |
                      ✓ BrowOuter.R               |
                      ✓ BrowOuter.R.001           |
                      ✓ CenterBrow                |
                      ✓ CheekLower.L              |
                      ✓ CheekLower.R              |
                      ✓ CheekUpper.L              |
                      ✓ CheekUpper.R              |
                      ✓ Eye.L.001                 |
                      ✓ Eye.R.001                 |
                      ✓ EyelidInner.L             |
                      ✓ EyelidInner.L.001         |
                      ✓ EyelidInner.R             |
                      ✓ EyelidInner.R.001         |
                      ✓ EyelidLower.L             |
                      ✓ EyelidLower.L.001         |
                      ✓ EyelidLower.R             |
                      ✓ EyelidLower.R.001         |
                      ✓ EyelidLowerInner.L        |
                      ✓ EyelidLowerInner.L.001    |
                      ✓ EyelidLowerInner.R        |
                      ✓ EyelidLowerInner.R.001    |
                      ✓ EyelidLowerOuter.L        |
                      ✓ EyelidLowerOuter.L.001    |
                      ✓ EyelidLowerOuter.R        |
                      ✓ EyelidLowerOuter.R.001    |
                      ✓ EyelidOuter.L             |
                      ✓ EyelidOuter.L.001         |
                      ✓ EyelidOuter.R             |
                      ✓ EyelidOuter.R.001         |
                      ✓ EyelidUpper.L             |
                      ✓ EyelidUpper.L.001         |
                      ✓ EyelidUpper.R             |
                      ✓ EyelidUpper.R.001         |
                      ✓ EyelidUpperInner.L        |
                      ✓ EyelidUpperInner.L.001    |
                      ✓ EyelidUpperInner.R        |
                      ✓ EyelidUpperInner.R.001    |
                      ✓ EyelidUpperOuter.L        |
                      ✓ EyelidUpperOuter.L.001    |
                      ✓ EyelidUpperOuter.R        |
                      ✓ EyelidUpperOuter.R.001    |
                      ✓ HairFront3                |
                      ✓ HairFront6                |
                      ✓ JawClench.L               |
                      ✓ JawClench.L.001           |
                      ✓ JawClench.L.002           |
                      ✓ JawClench.L.003           |
                      ✓ JawClench.R               |
                      ✓ JawClench.R.001           |
                      ✓ JawClench.R.002           |
                      ✓ JawClench.R.003           |
                      ✓ LipCorner.L               |
                      ✓ LipCorner.R               |
                      ✓ LipNasolabialCrease.L     |
                      ✓ LipNasolabialCrease.R     |
                      ✓ LipUpperInner.L           |
                      ✓ LipUpperInner.R           |
                      ✓ LipUpperMiddle            |
                      ✓ LipUpperOuter.L           |
                      ✓ LipUpperOuter.R           |
                      ✓ mouth_corner.L            |
                      ✓ mouth_corner.R            |
                      ✓ mouth_corner_copy_maxi.L  |
                      ✓ mouth_corner_copy_maxi.R  |
                      ✓ mouth_up_ctrl             |
                      ✓ NasolabialMouthCorner.L   |
                      ✓ NasolabialMouthCorner.R   |
                      ✓ NasolabialUpper.L         |
                      ✓ NasolabialUpper.R         |
                      ✓ Nose                      |
                      ✓ Nostril.L                 |
                      ✓ Nostril.R                 |
                      ✓ SquintInner.L             |
                      ✓ SquintInner.R             |
                      ✓ WidowPonytailHair5        |
                      ✓ HairFront1                |
                        ✓ HairFront2              |
                      ✓ HairFront4                |
                        ✓ HairFront5              |
                      ✓ WidowPonytailHair1        |
                        ✓ WidowPonytailHair2      |
                          ✓ WidowPonytailHair3    |
                            ✓ WidowPonytailHair4  |
                      ✓ WidowClassicHair1         |
                        ✓ WidowClassicHair2       |
                          ✓ WidowClassicHair3     |
                            ✓ WidowClassicHair4   |
                              ✓ WidowClassicHair5 |

Discovered bones: 328
Pruned bones: 147
Reduction: 181 bones (55.2%)

================================================================================
TREE COMPARISON 2: TOTAL ARMATURE vs PRUNED (aligned)
================================================================================

TOTAL ARMATURE (all bones)                        | PRUNED (aligned, reparented indent)
--------------------------------------------------+--------------------------------------------------
○ Widowmaker_Penis_IK2                            |
○ Widowmaker_Penis_IK3                            |
✓ Root                                            | ✓ Root
  ✓ ElbowIK.L                                     |
  ✓ ElbowIK.R                                     |
  ✓ Head_control                                  |
  ✓ KneeIK.L                                      |
  ✓ KneeIK.R                                      |
  ✓ HandIK.L                                      |
    ✓ Hand_OpenClose.L                            |   ✓ Hand_OpenClose.L
  ✓ HandIK.R                                      |
    ✓ Hand_OpenClose.R                            |   ✓ Hand_OpenClose.R
  ✓ Viewtarget                                    |
    ✓ Viewtarget.L                                |
    ✓ Viewtarget.R                                |
  ✓ FootIK.L                                      |
    ✓ ToeIK.L                                     |
      ✓ lToe                                      |   ✓ lToe
      ✓ BigToe.L                                  |   ✓ BigToe.L
        ✓ BigToe_2.L                              |     ✓ BigToe_2.L
      ✓ lFoot                                     |   ✓ lFoot
        ✓ lMetatarsals                            |     ✓ lMetatarsals
      ✓ SmallToe1.L                               |   ✓ SmallToe1.L
        ✓ SmallToe1_2.L                           |     ✓ SmallToe1_2.L
      ✓ SmallToe2.L                               |   ✓ SmallToe2.L
        ✓ SmallToe2_2.L                           |     ✓ SmallToe2_2.L
      ✓ SmallToe3.L                               |   ✓ SmallToe3.L
        ✓ SmallToe3_2.L                           |     ✓ SmallToe3_2.L
      ✓ SmallToe4.L                               |   ✓ SmallToe4.L
        ✓ SmallToe4_2.L                           |     ✓ SmallToe4_2.L
  ✓ FootIK.R                                      |
    ✓ ToeIK.R                                     |
      ✓ rToe                                      |   ✓ rToe
      ✓ BigToe.R                                  |   ✓ BigToe.R
        ✓ BigToe_2.R                              |     ✓ BigToe_2.R
      ✓ rFoot                                     |   ✓ rFoot
        ✓ rMetatarsals                            |     ✓ rMetatarsals
      ✓ SmallToe1.R                               |   ✓ SmallToe1.R
        ✓ SmallToe1_2.R                           |     ✓ SmallToe1_2.R
      ✓ SmallToe2.R                               |   ✓ SmallToe2.R
        ✓ SmallToe2_2.R                           |     ✓ SmallToe2_2.R
      ✓ SmallToe3.R                               |   ✓ SmallToe3.R
        ✓ SmallToe3_2.R                           |     ✓ SmallToe3_2.R
      ✓ SmallToe4.R                               |   ✓ SmallToe4.R
        ✓ SmallToe4_2.R                           |     ✓ SmallToe4_2.R
  ✓ Torso                                         |   ✓ Torso
    ✓ Hips                                        |     ✓ Hips
    ✓ Chest                                       |     ✓ Chest
      ✓ Breath_control                            |
    ✓ MCH-spine.001                               |
      ✓ MCH-spine                                 |
        ✓ tweak_spine.001                         |     ✓ tweak_spine.001
        ✓ tweak_spine                             |     ✓ tweak_spine
          ✓ Strapon_Bone_1                        |
            ✓ Strapon_Ball_L                      |
            ✓ Strapon_Ball_R                      |
            ✓ Strapon_Bone_2                      |
              ✓ Strapon_Bone_3                    |
                ✓ Strapon_Bone_4                  |
                  ✓ Strapon_Bone_5                |
    ✓ MCH-spine.002                               |
      ✓ MCH-pivot                                 |
        ✓ tweak_spine.002                         |     ✓ tweak_spine.002
      ✓ MCH-spine.003                             |
        ✓ tweak_spine.003                         |     ✓ tweak_spine.003
        ✓ MCH-spine.004                           |
          ✓ tweak_spine.004                       |     ✓ tweak_spine.004
            ✓ Backpack                            |       ✓ Backpack
              ✓ lWing1                            |         ✓ lWing1
              ✓ lWing2                            |         ✓ lWing2
              ✓ rWing1                            |         ✓ rWing1
              ✓ rWing2                            |         ✓ rWing2
    ✓ DEF-spine                                   |     ✓ DEF-spine
      ✓ Butt.L                                    |       ✓ Butt.L
      ✓ Butt.R                                    |       ✓ Butt.R
      ✓ pelvis                                    |       ✓ pelvis
      ✓ Vagina_bone_2                             |
      ✓ Anus_control                              |
        ✓ Anus_Open                               |
      ✓ Vagina_bone_1                             |
        ✓ Vagina_open                             |
      ✓ Penis_Base_Pel                            |
        ○ Widowmaker_Penis_IK1                    |
        ✓ Balls                                   |
          ✓ Balls 2                               |
        ✓ Shaft 1                                 |
          ✓ Rod                                   |
          ✓ Shaft 2                               |
            ✓ Shaft 3                             |
              ✓ Shaft 4                           |
                ✓ Shaft 5                         |
                  ✓ Foreskin                      |
      ✓ ThighBend.L.001                           |       ✓ ThighBend.L.001
        ✓ lThighBend                              |         ✓ lThighBend
        ✓ ThighBend.L.002                         |         ✓ ThighBend.L.002
        ✓ lThighTwist                             |         ✓ lThighTwist
          ✓ lThighTwistForArmor                   |           ✓ lThighTwistForArmor
        ✓ Knee.L                                  |         ✓ Knee.L
          ✓ Knee_control.L                        |
          ✓ ShinIK.L                              |
            ✓ lShin                               |           ✓ lShin
              ✓ lShinForArmor1                    |             ✓ lShinForArmor1
              ✓ lShinForArmor2                    |             ✓ lShinForArmor2
      ✓ ThighBend.R.001                           |       ✓ ThighBend.R.001
        ✓ rThighBend                              |         ✓ rThighBend
        ✓ ThighBend.R.002                         |         ✓ ThighBend.R.002
        ✓ rThighTwist                             |         ✓ rThighTwist
          ✓ rThighTwistForArmor                   |           ✓ rThighTwistForArmor
        ✓ Knee.R                                  |         ✓ Knee.R
          ✓ Knee_control.R                        |
          ✓ ShinIK.R                              |
            ✓ rShin                               |           ✓ rShin
              ✓ rShinForArmor1                    |             ✓ rShinForArmor1
              ✓ rShinForArmor2                    |             ✓ rShinForArmor2
      ✓ abdomenLower                              |       ✓ abdomenLower
        ✓ abdomenUpper                            |         ✓ abdomenUpper
          ✓ chestLower                            |           ✓ chestLower
            ✓ Breast.L                            |             ✓ Breast.L
            ✓ Breast.R                            |             ✓ Breast.R
            ✓ chestUpper                          |             ✓ chestUpper
              ✓ NeckControl                       |
              ✓ Shoulder.R                        |               ✓ Shoulder.R
                ✓ ArmIK1.R                        |
                  ✓ ArmIK1.R.001                  |
                  ✓ rShldrTwist                   |                 ✓ rShldrTwist
                    ✓ rShldrTwistForArmor         |                   ✓ rShldrTwistForArmor
                  ✓ rShldrBend                    |                 ✓ rShldrBend
                    ✓ rShoulder1                  |                   ✓ rShoulder1
                      ✓ lShoulder2                |                     ✓ lShoulder2
                  ✓ Elbow.R                       |                 ✓ Elbow.R
                    ✓ Elbow_control.R             |
                    ✓ ArmIK2.R                    |
                      ✓ rForearmTwist             |
                      ✓ rForearmBend              |
                        ✓ rForearmBendForArmor1   |
                        ✓ rForearmBendForArmor2   |
                      ✓ rHand                     |                   ✓ rHand
                        ✓ Thumb1.R                |                     ✓ Thumb1.R
                          ✓ Thumb2.R              |                       ✓ Thumb2.R
                            ✓ Thumb3.R            |                         ✓ Thumb3.R
                        ✓ Carpal1.R               |                     ✓ Carpal1.R
                          ✓ Index1.R              |                       ✓ Index1.R
                            ✓ Index2.R            |                         ✓ Index2.R
                              ✓ Index3.R          |                           ✓ Index3.R
                        ✓ Carpal2.R               |                     ✓ Carpal2.R
                          ✓ Mid1.R                |                       ✓ Mid1.R
                            ✓ Mid2.R              |                         ✓ Mid2.R
                              ✓ Mid3.R            |                           ✓ Mid3.R
                        ✓ Carpal3.R               |                     ✓ Carpal3.R
                          ✓ Ring1.R               |                       ✓ Ring1.R
                            ✓ Ring2.R             |                         ✓ Ring2.R
                              ✓ Ring3.R           |                           ✓ Ring3.R
                        ✓ Carpal4.R               |                     ✓ Carpal4.R
                          ✓ Pinky1.R              |                       ✓ Pinky1.R
                            ✓ Pinky2.R            |                         ✓ Pinky2.R
                              ✓ Pinky3.R          |                           ✓ Pinky3.R
              ✓ Shoulder.L                        |               ✓ Shoulder.L
                ✓ ArmIK1.L                        |
                  ✓ ArmIK1.L.001                  |
                  ✓ lShldrTwist                   |                 ✓ lShldrTwist
                    ✓ lShldrTwistForArmor         |                   ✓ lShldrTwistForArmor
                  ✓ lShldrBend                    |                 ✓ lShldrBend
                    ✓ lShoulder1                  |                   ✓ lShoulder1
                      ✓ rShoulder2                |                     ✓ rShoulder2
                  ✓ Elbow.L                       |                 ✓ Elbow.L
                    ✓ Elbow_control.L             |
                    ✓ ArmIK2.L                    |
                      ✓ lForearmTwist             |
                      ✓ lForearmBend              |
                        ✓ lForearmBendForArmor1   |
                        ✓ lForearmBendForArmor2   |
                        ✓ Rocket                  |                   ✓ Rocket
                      ✓ lHand                     |                   ✓ lHand
                        ✓ Thumb1.L                |                     ✓ Thumb1.L
                          ✓ Thumb2.L              |                       ✓ Thumb2.L
                            ✓ Thumb3.L            |                         ✓ Thumb3.L
                        ✓ Carpal1.L               |                     ✓ Carpal1.L
                          ✓ Index1.L              |                       ✓ Index1.L
                            ✓ Index2.L            |                         ✓ Index2.L
                              ✓ Index3.L          |                           ✓ Index3.L
                        ✓ Carpal2.L               |                     ✓ Carpal2.L
                          ✓ Mid1.L                |                       ✓ Mid1.L
                            ✓ Mid2.L              |                         ✓ Mid2.L
                              ✓ Mid3.L            |                           ✓ Mid3.L
                        ✓ Carpal3.L               |                     ✓ Carpal3.L
                          ✓ Ring1.L               |                       ✓ Ring1.L
                            ✓ Ring2.L             |                         ✓ Ring2.L
                              ✓ Ring3.L           |                           ✓ Ring3.L
                        ✓ Carpal4.L               |                     ✓ Carpal4.L
                          ✓ Pinky1.L              |                       ✓ Pinky1.L
                            ✓ Pinky2.L            |                         ✓ Pinky2.L
                              ✓ Pinky3.L          |                           ✓ Pinky3.L
              ✓ neckLower                         |               ✓ neckLower
                ✓ neckUpper                       |                 ✓ neckUpper
                  ✓ head                          |                   ✓ head
                    ✓ Blink                       |
                    ✓ Ear.L                       |
                    ✓ Ear.R                       |
                    ✓ Eye.L                       |
                    ✓ Eye.R                       |
                    ✓ mouth_ctrl                  |
                    ✓ upperTeeth                  |
                    ✓ maxi                        |                     ✓ maxi
                      ✓ lowerTeeth                |
                      ✓ mouth_low_ctrl            |
                      ✓ tongue01                  |
                      ✓ MCH-tongue.001            |
                        ✓ tongue04                |
                      ✓ MCH-tongue.002            |
                        ✓ tongue03                |
                      ✓ MCH-tongue.003            |
                        ✓ tongue02                |
                      ✓ tongue_control            |
                        ✓ tongue_5                |
                          ✓ tongue044             |
                            ✓ tongue033           |
                              ✓ tongue022         |
                                ✓ tongue011       |
                      ✓ lowerFaceRig              |                       ✓ lowerFaceRig
                        ✓ Chin                    |
                        ✓ LipLowerInner.L         |
                        ✓ LipLowerInner.R         |
                        ✓ LipLowerMiddle          |
                        ✓ LipLowerOuter.L         |
                        ✓ LipLowerOuter.R         |
                        ✓ mouth_corner_low.L      |
                        ✓ mouth_corner_low.R      |
                        ✓ NasolabialLower.L       |
                        ✓ NasolabialLower.R       |
                    ✓ upperFaceRig                |                     ✓ upperFaceRig
                      ✓ bone_0396                 |
                      ✓ bone_0397                 |
                      ✓ bone_0398                 |
                      ✓ bone_0399                 |
                      ✓ BrowInner.L               |
                      ✓ BrowInner.R               |
                      ✓ BrowMid.L                 |
                      ✓ BrowMid.R                 |
                      ✓ BrowOuter.L               |
                      ✓ BrowOuter.L.001           |
                      ✓ BrowOuter.R               |
                      ✓ BrowOuter.R.001           |
                      ✓ CenterBrow                |
                      ✓ CheekLower.L              |
                      ✓ CheekLower.R              |
                      ✓ CheekUpper.L              |
                      ✓ CheekUpper.R              |
                      ✓ Eye.L.001                 |
                      ✓ Eye.R.001                 |
                      ✓ EyelidInner.L             |
                      ✓ EyelidInner.L.001         |
                      ✓ EyelidInner.R             |
                      ✓ EyelidInner.R.001         |
                      ✓ EyelidLower.L             |
                      ✓ EyelidLower.L.001         |
                      ✓ EyelidLower.R             |
                      ✓ EyelidLower.R.001         |
                      ✓ EyelidLowerInner.L        |
                      ✓ EyelidLowerInner.L.001    |
                      ✓ EyelidLowerInner.R        |
                      ✓ EyelidLowerInner.R.001    |
                      ✓ EyelidLowerOuter.L        |
                      ✓ EyelidLowerOuter.L.001    |
                      ✓ EyelidLowerOuter.R        |
                      ✓ EyelidLowerOuter.R.001    |
                      ✓ EyelidOuter.L             |
                      ✓ EyelidOuter.L.001         |
                      ✓ EyelidOuter.R             |
                      ✓ EyelidOuter.R.001         |
                      ✓ EyelidUpper.L             |
                      ✓ EyelidUpper.L.001         |
                      ✓ EyelidUpper.R             |
                      ✓ EyelidUpper.R.001         |
                      ✓ EyelidUpperInner.L        |
                      ✓ EyelidUpperInner.L.001    |
                      ✓ EyelidUpperInner.R        |
                      ✓ EyelidUpperInner.R.001    |
                      ✓ EyelidUpperOuter.L        |
                      ✓ EyelidUpperOuter.L.001    |
                      ✓ EyelidUpperOuter.R        |
                      ✓ EyelidUpperOuter.R.001    |
                      ✓ HairFront3                |                       ✓ HairFront3
                      ✓ HairFront6                |                       ✓ HairFront6
                      ✓ JawClench.L               |
                      ✓ JawClench.L.001           |
                      ✓ JawClench.L.002           |
                      ✓ JawClench.L.003           |
                      ✓ JawClench.R               |
                      ✓ JawClench.R.001           |
                      ✓ JawClench.R.002           |
                      ✓ JawClench.R.003           |
                      ✓ LipCorner.L               |
                      ✓ LipCorner.R               |
                      ✓ LipNasolabialCrease.L     |
                      ✓ LipNasolabialCrease.R     |
                      ✓ LipUpperInner.L           |
                      ✓ LipUpperInner.R           |
                      ✓ LipUpperMiddle            |
                      ✓ LipUpperOuter.L           |
                      ✓ LipUpperOuter.R           |
                      ✓ mouth_corner.L            |
                      ✓ mouth_corner.R            |
                      ✓ mouth_corner_copy_maxi.L  |
                      ✓ mouth_corner_copy_maxi.R  |
                      ✓ mouth_up_ctrl             |
                      ✓ NasolabialMouthCorner.L   |
                      ✓ NasolabialMouthCorner.R   |
                      ✓ NasolabialUpper.L         |
                      ✓ NasolabialUpper.R         |
                      ✓ Nose                      |
                      ✓ Nostril.L                 |
                      ✓ Nostril.R                 |
                      ✓ SquintInner.L             |
                      ✓ SquintInner.R             |
                      ✓ WidowPonytailHair5        |                       ✓ WidowPonytailHair5
                      ✓ HairFront1                |                       ✓ HairFront1
                        ✓ HairFront2              |                         ✓ HairFront2
                      ✓ HairFront4                |                       ✓ HairFront4
                        ✓ HairFront5              |                         ✓ HairFront5
                      ✓ WidowPonytailHair1        |                       ✓ WidowPonytailHair1
                        ✓ WidowPonytailHair2      |                         ✓ WidowPonytailHair2
                          ✓ WidowPonytailHair3    |                           ✓ WidowPonytailHair3
                            ✓ WidowPonytailHair4  |                             ✓ WidowPonytailHair4
                      ✓ WidowClassicHair1         |                       ✓ WidowClassicHair1
                        ✓ WidowClassicHair2       |                         ✓ WidowClassicHair2
                          ✓ WidowClassicHair3     |                           ✓ WidowClassicHair3
                            ✓ WidowClassicHair4   |                             ✓ WidowClassicHair4
                              ✓ WidowClassicHair5 |                               ✓ WidowClassicHair5

Total armature bones: 328
Pruned bones: 147
Overall reduction: 181 bones (55.2%)

================================================================================
END OF REPORT
================================================================================