"""
JEAGER - Constraint Mapper
Generates constraints between Rigify metarig and target (maniac) armature
for Mixamo animation retargeting.

Run in Blender 3.6+ Script Editor.
Author: Rafael + Casey
"""

import bpy
import os
from pathlib import Path


def get_armature_items(self, context):
    """Dynamically populate armature dropdown from scene."""
    items = []
    
    for obj in bpy.data.objects:
        if obj.type == 'ARMATURE':
            # Create enum item: (identifier, name, description)
            items.append((obj.name, obj.name, f"Armature: {obj.name}"))
    
    if not items:
        items.append(("NONE", "No armatures found", "No armatures in scene"))
    
    return items


class JEAGER_OT_ConstraintMapper(bpy.types.Operator):
    """Map Mixamo → Rigify → Target armature via constraints"""
    bl_idname = "jeager.constraint_mapper"
    bl_label = "JEAGER: Constraint Mapper"
    bl_options = {'REGISTER', 'UNDO'}
    
    # Dropdown properties (dynamically populated)
    mixamo_armature: bpy.props.EnumProperty(
        name="Mixamo Animation",
        description="Armature with Mixamo animation",
        items=get_armature_items
    )
    
    rigify_armature: bpy.props.EnumProperty(
        name="Rigify Metarig",
        description="Scaled Rigify metarig (generated or manual)",
        items=get_armature_items
    )
    
    target_armature: bpy.props.EnumProperty(
        name="Target Armature",
        description="Target armature (maniac rig) to constrain",
        items=get_armature_items
    )
    
    # Checkbox properties
    test_run: bpy.props.BoolProperty(
        name="Test Run (Simulate)",
        description="Preview mapping without creating constraints",
        default=True
    )
    
    generate_json: bpy.props.BoolProperty(
        name="Generate JSON Files",
        description="Export mapping data to JSON files",
        default=False
    )
    
    # Folder picker
    output_folder: bpy.props.StringProperty(
        name="Output Folder",
        description="Folder to save JSON files",
        default="",
        subtype='DIR_PATH'
    )
    
    def invoke(self, context, event):
        """Called when operator is invoked - shows dialog."""
        # Set default output folder to blend file location
        if bpy.data.filepath:
            self.output_folder = str(Path(bpy.data.filepath).parent)
        else:
            self.output_folder = str(Path.home())
        
        return context.window_manager.invoke_props_dialog(self, width=500)
    
    def draw(self, context):
        """Draw custom UI in the dialog."""
        layout = self.layout
        
        # Header
        box = layout.box()
        box.label(text="JEAGER Constraint Mapper", icon='CON_ARMATURE')
        box.label(text="Map Mixamo → Rigify → Target armature", icon='INFO')
        
        layout.separator()
        
        # Armature Selection
        box = layout.box()
        box.label(text="Armature Selection:", icon='ARMATURE_DATA')
        
        col = box.column(align=True)
        col.prop(self, "mixamo_armature", text="Mixamo Animation")
        col.prop(self, "rigify_armature", text="Rigify Metarig")
        col.prop(self, "target_armature", text="Target Armature")
        
        layout.separator()
        
        # Options
        box = layout.box()
        box.label(text="Options:", icon='SETTINGS')
        
        col = box.column(align=True)
        col.prop(self, "test_run")
        col.prop(self, "generate_json")
        
        # Conditional folder picker (only if generate_json is enabled)
        if self.generate_json:
            col.separator()
            col.prop(self, "output_folder")
            
            # Show info about what will be generated
            info_box = box.box()
            info_box.label(text="Will generate:", icon='FILE_FOLDER')
            info_box.label(text="  • mixamo_to_rigify_mapping.json")
            info_box.label(text="  • rigify_to_target_mapping.json")
            info_box.label(text="  • constraint_report.json")
        
        layout.separator()
        
        # Status info
        if self.test_run:
            info = layout.box()
            info.label(text="⚠ Test mode: No constraints will be created", icon='INFO')
            info.label(text="Console output only (check System Console)")
        else:
            warning = layout.box()
            warning.label(text="⚠ LIVE MODE: Will create constraints!", icon='ERROR')
            warning.label(text="Make sure to save your file first!")
    
    def execute(self, context):
        """Main execution - called when user clicks OK."""
        
        print("\n" + "="*80)
        print("JEAGER CONSTRAINT MAPPER - Starting...")
        print("="*80)
        
        # Validate selections
        if self.mixamo_armature == "NONE" or self.rigify_armature == "NONE" or self.target_armature == "NONE":
            self.report({'ERROR'}, "Please select all three armatures")
            return {'CANCELLED'}
        
        # Check if same armature selected multiple times
        selected = [self.mixamo_armature, self.rigify_armature, self.target_armature]
        if len(set(selected)) != 3:
            self.report({'ERROR'}, "All three armatures must be different")
            return {'CANCELLED'}
        
        # Get armature objects
        mixamo_obj = bpy.data.objects.get(self.mixamo_armature)
        rigify_obj = bpy.data.objects.get(self.rigify_armature)
        target_obj = bpy.data.objects.get(self.target_armature)
        
        print(f"\nMixamo: {mixamo_obj.name} ({len(mixamo_obj.data.bones)} bones)")
        print(f"Rigify: {rigify_obj.name} ({len(rigify_obj.data.bones)} bones)")
        print(f"Target: {target_obj.name} ({len(target_obj.data.bones)} bones)")
        print(f"\nTest mode: {self.test_run}")
        print(f"Generate JSON: {self.generate_json}")
        
        if self.generate_json:
            print(f"Output folder: {self.output_folder}")
        
        # ============================================================
        # PHASE 1: Map Mixamo → Rigify
        # ============================================================
        print("\n" + "-"*80)
        print("PHASE 1: Mapping Mixamo → Rigify")
        print("-"*80)
        
        mixamo_to_rigify = self.map_mixamo_to_rigify(mixamo_obj, rigify_obj)
        
        print(f"\nMapped {len(mixamo_to_rigify)} bone pairs")
        for mixamo_bone, rigify_bone in list(mixamo_to_rigify.items())[:5]:
            print(f"  {mixamo_bone} → {rigify_bone}")
        if len(mixamo_to_rigify) > 5:
            print(f"  ... and {len(mixamo_to_rigify) - 5} more")
        
        # ============================================================
        # PHASE 2: Map Rigify → Target (with BONEY classification)
        # ============================================================
        print("\n" + "-"*80)
        print("PHASE 2: Mapping Rigify → Target")
        print("-"*80)
        
        rigify_to_target = self.map_rigify_to_target(rigify_obj, target_obj)
        
        print(f"\nMapped {len(rigify_to_target)} bone pairs")
        for rigify_bone, target_bone in list(rigify_to_target.items())[:5]:
            print(f"  {rigify_bone} → {target_bone}")
        if len(rigify_to_target) > 5:
            print(f"  ... and {len(rigify_to_target) - 5} more")
        
        # ============================================================
        # PHASE 3: Generate Constraints
        # ============================================================
        if not self.test_run:
            print("\n" + "-"*80)
            print("PHASE 3: Creating Constraints")
            print("-"*80)
            
            constraint_count = self.create_constraints(rigify_obj, target_obj, rigify_to_target)
            
            print(f"\n✓ Created {constraint_count} constraints")
            self.report({'INFO'}, f"Created {constraint_count} constraints on {target_obj.name}")
        else:
            print("\n⚠ Test mode - skipping constraint creation")
            self.report({'INFO'}, f"Test run complete - check console for details")
        
        # ============================================================
        # PHASE 4: Generate JSON (if enabled)
        # ============================================================
        if self.generate_json:
            print("\n" + "-"*80)
            print("PHASE 4: Generating JSON Files")
            print("-"*80)
            
            self.export_json(mixamo_to_rigify, rigify_to_target)
            
            print(f"\n✓ JSON files saved to: {self.output_folder}")
            self.report({'INFO'}, f"JSON files saved to {self.output_folder}")
        
        print("\n" + "="*80)
        print("JEAGER CONSTRAINT MAPPER - Complete!")
        print("="*80 + "\n")
        
        return {'FINISHED'}
    
    def map_mixamo_to_rigify(self, mixamo_obj, rigify_obj):
        """Map Mixamo bone names to Rigify bone names."""
        mapping = {}
        
        # Hardcoded Mixamo → Rigify mapping (standard humanoid)
        # This is the known pattern for Mixamo → Rigify conversion
        MIXAMO_TO_RIGIFY_NAMES = {
            "mixamorig:Hips": "pelvis",
            "mixamorig:Spine": "spine",
            "mixamorig:Spine1": "spine.001",
            "mixamorig:Spine2": "spine.002",
            "mixamorig:Neck": "spine.004",
            "mixamorig:Head": "spine.006",
            
            # Left leg
            "mixamorig:LeftUpLeg": "thigh.L",
            "mixamorig:LeftLeg": "shin.L",
            "mixamorig:LeftFoot": "foot.L",
            "mixamorig:LeftToeBase": "toe.L",
            
            # Right leg
            "mixamorig:RightUpLeg": "thigh.R",
            "mixamorig:RightLeg": "shin.R",
            "mixamorig:RightFoot": "foot.R",
            "mixamorig:RightToeBase": "toe.R",
            
            # Left arm
            "mixamorig:LeftShoulder": "shoulder.L",
            "mixamorig:LeftArm": "upper_arm.L",
            "mixamorig:LeftForeArm": "forearm.L",
            "mixamorig:LeftHand": "hand.L",
            
            # Right arm
            "mixamorig:RightShoulder": "shoulder.R",
            "mixamorig:RightArm": "upper_arm.R",
            "mixamorig:RightForeArm": "forearm.R",
            "mixamorig:RightHand": "hand.R",
            
            # Left hand fingers
            "mixamorig:LeftHandThumb1": "thumb.01.L",
            "mixamorig:LeftHandThumb2": "thumb.02.L",
            "mixamorig:LeftHandThumb3": "thumb.03.L",
            "mixamorig:LeftHandIndex1": "f_index.01.L",
            "mixamorig:LeftHandIndex2": "f_index.02.L",
            "mixamorig:LeftHandIndex3": "f_index.03.L",
            "mixamorig:LeftHandMiddle1": "f_middle.01.L",
            "mixamorig:LeftHandMiddle2": "f_middle.02.L",
            "mixamorig:LeftHandMiddle3": "f_middle.03.L",
            "mixamorig:LeftHandRing1": "f_ring.01.L",
            "mixamorig:LeftHandRing2": "f_ring.02.L",
            "mixamorig:LeftHandRing3": "f_ring.03.L",
            "mixamorig:LeftHandPinky1": "f_pinky.01.L",
            "mixamorig:LeftHandPinky2": "f_pinky.02.L",
            "mixamorig:LeftHandPinky3": "f_pinky.03.L",
            
            # Right hand fingers
            "mixamorig:RightHandThumb1": "thumb.01.R",
            "mixamorig:RightHandThumb2": "thumb.02.R",
            "mixamorig:RightHandThumb3": "thumb.03.R",
            "mixamorig:RightHandIndex1": "f_index.01.R",
            "mixamorig:RightHandIndex2": "f_index.02.R",
            "mixamorig:RightHandIndex3": "f_index.03.R",
            "mixamorig:RightHandMiddle1": "f_middle.01.R",
            "mixamorig:RightHandMiddle2": "f_middle.02.R",
            "mixamorig:RightHandMiddle3": "f_middle.03.R",
            "mixamorig:RightHandRing1": "f_ring.01.R",
            "mixamorig:RightHandRing2": "f_ring.02.R",
            "mixamorig:RightHandRing3": "f_ring.03.R",
            "mixamorig:RightHandPinky1": "f_pinky.01.R",
            "mixamorig:RightHandPinky2": "f_pinky.02.R",
            "mixamorig:RightHandPinky3": "f_pinky.03.R",
        }
        
        # Map only bones that exist in both armatures
        for mixamo_name, rigify_name in MIXAMO_TO_RIGIFY_NAMES.items():
            if mixamo_name in mixamo_obj.data.bones and rigify_name in rigify_obj.data.bones:
                mapping[mixamo_name] = rigify_name
        
        return mapping
    
    def map_rigify_to_target(self, rigify_obj, target_obj):
        """Map Rigify bones to target (maniac) bones - spatial + name matching."""
        mapping = {}
        
        # TODO: Load BONEY classification to filter KEEP bones
        # For now, use simple name-based matching
        
        # Simple pattern: try to match by similar names
        import re
        
        for rigify_bone in rigify_obj.data.bones:
            # Try to find matching target bone by name similarity
            rigify_name_clean = rigify_bone.name.lower().replace(".", "_")
            
            best_match = None
            best_score = 0
            
            for target_bone in target_obj.data.bones:
                target_name_clean = target_bone.name.lower().replace(".", "_")
                
                # Simple scoring: count matching substrings
                score = 0
                
                # Check for common patterns
                if "thigh" in rigify_name_clean and "thigh" in target_name_clean:
                    score += 10
                if "shin" in rigify_name_clean and ("shin" in target_name_clean or "calf" in target_name_clean):
                    score += 10
                if "foot" in rigify_name_clean and "foot" in target_name_clean:
                    score += 10
                if "spine" in rigify_name_clean and "spine" in target_name_clean:
                    score += 10
                if "arm" in rigify_name_clean and "arm" in target_name_clean:
                    score += 5
                
                # Check for L/R matching
                if ".l" in rigify_name_clean or "_l" in rigify_name_clean:
                    if "_l" in target_name_clean or ".l" in target_name_clean:
                        score += 5
                if ".r" in rigify_name_clean or "_r" in rigify_name_clean:
                    if "_r" in target_name_clean or ".r" in target_name_clean:
                        score += 5
                
                if score > best_score:
                    best_score = score
                    best_match = target_bone.name
            
            if best_match and best_score >= 5:  # Minimum confidence threshold
                mapping[rigify_bone.name] = best_match
        
        return mapping
    
    def create_constraints(self, rigify_obj, target_obj, mapping):
        """Create Copy Rotation constraints on target bones."""
        constraint_count = 0
        
        # Switch to pose mode on target
        bpy.context.view_layer.objects.active = target_obj
        bpy.ops.object.mode_set(mode='POSE')
        
        for rigify_bone_name, target_bone_name in mapping.items():
            target_pose_bone = target_obj.pose.bones.get(target_bone_name)
            
            if target_pose_bone:
                # Add Copy Rotation constraint
                constraint = target_pose_bone.constraints.new('COPY_ROTATION')
                constraint.name = f"JEAGER_{rigify_bone_name}"
                constraint.target = rigify_obj
                constraint.subtarget = rigify_bone_name
                constraint.target_space = 'WORLD'
                constraint.owner_space = 'WORLD'
                constraint.mix_mode = 'REPLACE'
                
                constraint_count += 1
        
        bpy.ops.object.mode_set(mode='OBJECT')
        
        return constraint_count
    
    def export_json(self, mixamo_to_rigify, rigify_to_target):
        """Export mapping data to JSON files."""
        import json
        
        output_path = Path(self.output_folder)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Export Mixamo → Rigify mapping
        mixamo_file = output_path / "mixamo_to_rigify_mapping.json"
        with open(mixamo_file, 'w') as f:
            json.dump(mixamo_to_rigify, f, indent=2)
        print(f"  ✓ {mixamo_file.name}")
        
        # Export Rigify → Target mapping
        rigify_file = output_path / "rigify_to_target_mapping.json"
        with open(rigify_file, 'w') as f:
            json.dump(rigify_to_target, f, indent=2)
        print(f"  ✓ {rigify_file.name}")
        
        # Export full report
        report = {
            "mixamo_to_rigify": mixamo_to_rigify,
            "rigify_to_target": rigify_to_target,
            "total_mapped_bones": len(rigify_to_target),
            "test_run": self.test_run
        }
        
        report_file = output_path / "constraint_report.json"
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"  ✓ {report_file.name}")


def register():
    """Register Blender operator."""
    bpy.utils.register_class(JEAGER_OT_ConstraintMapper)


def unregister():
    """Unregister Blender operator."""
    bpy.utils.unregister_class(JEAGER_OT_ConstraintMapper)


if __name__ == "__main__":
    # Unregister if already registered (for development)
    try:
        unregister()
    except:
        pass
    
    # Register operator
    register()
    
    print("JEAGER Constraint Mapper registered.")
    print("Opening dialog...")
    
    # Show dialog
    bpy.ops.jeager.constraint_mapper('INVOKE_DEFAULT')
