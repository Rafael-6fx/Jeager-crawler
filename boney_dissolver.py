"""
BONEY - Bone Dissolver
Dissolves bones marked for deletion in bone collections.
Transfers vertex group weights to parent bones.
Run inside Blender 4.5+ Script Editor AFTER running boney_crawler.py

Author: Rafael + Amp
Version: 1.0 - Dissolver
"""

import bpy
from collections import defaultdict

# ============================================================================
# CONFIGURATION
# ============================================================================

USE_ACTIVE_ARMATURE = True
OUTPUT_TO_PYTHON_CONSOLE = True
DRY_RUN = True  # Set to False to actually delete bones

# ============================================================================
# CONSOLE OUTPUT
# ============================================================================

def console_print(text):
    """Print to both system console AND Blender's Python Console."""
    print(text)
    
    if OUTPUT_TO_PYTHON_CONSOLE:
        for window in bpy.context.window_manager.windows:
            for area in window.screen.areas:
                if area.type == 'CONSOLE':
                    ctx = {
                        'window': window,
                        'screen': window.screen,
                        'area': area,
                    }
                    for region in area.regions:
                        if region.type == 'WINDOW':
                            ctx['region'] = region
                            break
                    
                    with bpy.context.temp_override(**ctx):
                        for line in text.split('\n'):
                            bpy.ops.console.scrollback_append(text=line, type='OUTPUT')
                    break

# ============================================================================
# WEIGHT TRANSFER
# ============================================================================

def transfer_vertex_group_weights(mesh_obj, source_vg_name, target_vg_name):
    """
    Transfer all weights from source vertex group to target vertex group.
    Adds weights (doesn't replace) to handle multiple bones dissolving to same parent.
    
    Returns:
        dict with transfer stats
    """
    source_vg = mesh_obj.vertex_groups.get(source_vg_name)
    
    if not source_vg:
        return {
            'vertices_affected': 0,
            'total_weight_transferred': 0.0,
            'status': 'NO_SOURCE_VG'
        }
    
    # Get or create target vertex group
    target_vg = mesh_obj.vertex_groups.get(target_vg_name)
    if not target_vg:
        target_vg = mesh_obj.vertex_groups.new(name=target_vg_name)
    
    vertices_affected = 0
    total_weight = 0.0
    
    for vertex in mesh_obj.data.vertices:
        try:
            # Get weight from source
            source_weight = source_vg.weight(vertex.index)
            
            # Get existing weight from target (if any)
            try:
                target_weight = target_vg.weight(vertex.index)
            except RuntimeError:
                target_weight = 0.0
            
            # Add weights (sum)
            new_weight = source_weight + target_weight
            
            # Apply new weight
            target_vg.add([vertex.index], new_weight, 'REPLACE')
            
            vertices_affected += 1
            total_weight += source_weight
            
        except RuntimeError:
            # Vertex not in source group - expected, skip
            pass
    
    return {
        'vertices_affected': vertices_affected,
        'total_weight_transferred': total_weight,
        'status': 'SUCCESS'
    }


def normalize_vertex_weights(mesh_obj, vertex_index):
    """
    Normalize weights for a single vertex so they sum to 1.0.
    Called after weight transfer to prevent sum > 1.0 issues.
    """
    total_weight = 0.0
    vertex_weights = []
    
    # Collect all weights for this vertex
    for vg in mesh_obj.vertex_groups:
        try:
            weight = vg.weight(vertex_index)
            vertex_weights.append((vg, weight))
            total_weight += weight
        except RuntimeError:
            # Vertex not in this group
            pass
    
    # Normalize if needed
    if total_weight > 1.0:
        for vg, weight in vertex_weights:
            normalized_weight = weight / total_weight
            vg.add([vertex_index], normalized_weight, 'REPLACE')
        return True
    
    return False


# ============================================================================
# BONE DISSOLUTION
# ============================================================================

def get_bones_to_dissolve(armature_obj):
    """
    Find all bones in collections starting with '2DELETE_'.
    Returns dict: {bone_name: collection_name}
    """
    bones_to_dissolve = {}
    
    for collection in armature_obj.data.collections:
        if collection.name.startswith('2DELETE_'):
            for bone in collection.bones:
                bones_to_dissolve[bone.name] = collection.name
    
    return bones_to_dissolve


def get_dissolution_order(armature_obj, bone_names):
    """
    Order bones for dissolution: leaves first, then parents.
    This prevents reparenting issues.
    
    Returns:
        List of bone names in dissolution order
    """
    # Build parent-child map
    bone_depths = {}
    
    for bone_name in bone_names:
        bone = armature_obj.data.bones.get(bone_name)
        if not bone:
            continue
        
        # Calculate depth (distance from root)
        depth = 0
        current = bone
        while current.parent:
            depth += 1
            current = current.parent
        
        bone_depths[bone_name] = depth
    
    # Sort by depth (deepest first = leaves first)
    sorted_bones = sorted(bone_depths.items(), key=lambda x: x[1], reverse=True)
    
    return [bone_name for bone_name, depth in sorted_bones]


def get_affected_meshes(armature_obj):
    """Find all meshes parented to this armature."""
    meshes = []
    for obj in bpy.data.objects:
        if obj.type == 'MESH' and obj.parent == armature_obj:
            meshes.append(obj)
    return meshes


def dissolve_bone(armature_obj, bone_name, affected_meshes, dry_run=True):
    """
    Dissolve a single bone:
    1. Transfer vertex group weights to parent (all meshes)
    2. Reparent children to parent
    3. Delete bone (if not dry_run)
    
    Returns:
        dict with dissolution stats
    """
    bone = armature_obj.data.bones.get(bone_name)
    
    if not bone:
        return {
            'status': 'ERROR',
            'error': 'Bone not found',
            'bone_name': bone_name
        }
    
    parent_bone = bone.parent
    
    if not parent_bone:
        return {
            'status': 'ERROR',
            'error': 'No parent (root bone cannot be dissolved)',
            'bone_name': bone_name
        }
    
    stats = {
        'status': 'SUCCESS',
        'bone_name': bone_name,
        'parent_name': parent_bone.name,
        'children_count': len(bone.children),
        'meshes_affected': 0,
        'total_vertices_transferred': 0,
        'total_weight_transferred': 0.0,
        'meshes_processed': []
    }
    
    # 1. Transfer weights across all meshes
    for mesh_obj in affected_meshes:
        if bone_name in mesh_obj.vertex_groups:
            transfer_stats = transfer_vertex_group_weights(
                mesh_obj, 
                bone_name, 
                parent_bone.name
            )
            
            stats['meshes_affected'] += 1
            stats['total_vertices_transferred'] += transfer_stats['vertices_affected']
            stats['total_weight_transferred'] += transfer_stats['total_weight_transferred']
            stats['meshes_processed'].append({
                'mesh_name': mesh_obj.name,
                'vertices': transfer_stats['vertices_affected'],
                'weight': transfer_stats['total_weight_transferred']
            })
            
            # Remove old vertex group (only if not dry run)
            if not dry_run:
                mesh_obj.vertex_groups.remove(mesh_obj.vertex_groups[bone_name])
    
    # 2. Reparent children (requires edit mode)
    if not dry_run:
        # Switch to edit mode
        bpy.ops.object.mode_set(mode='OBJECT')
        bpy.ops.object.select_all(action='DESELECT')
        armature_obj.select_set(True)
        bpy.context.view_layer.objects.active = armature_obj
        bpy.ops.object.mode_set(mode='EDIT')
        
        edit_bone = armature_obj.data.edit_bones.get(bone_name)
        edit_parent = armature_obj.data.edit_bones.get(parent_bone.name)
        
        if edit_bone and edit_parent:
            # Reparent all children
            for child in list(edit_bone.children):
                child.parent = edit_parent
            
            # 3. Delete bone
            armature_obj.data.edit_bones.remove(edit_bone)
        
        # Return to object mode
        bpy.ops.object.mode_set(mode='OBJECT')
    
    return stats


# ============================================================================
# MAIN DISSOLVER
# ============================================================================

def run_dissolver(dry_run=True):
    """Main dissolver execution."""
    console_print("\n" + "="*80)
    console_print("BONEY DISSOLVER - Starting...")
    if dry_run:
        console_print("⚠ DRY RUN MODE - No bones will be deleted")
    else:
        console_print("🔥 LIVE MODE - Bones WILL be deleted")
    console_print("="*80)
    
    # Get armature
    if USE_ACTIVE_ARMATURE:
        armature_obj = bpy.context.active_object
        if not armature_obj or armature_obj.type != 'ARMATURE':
            console_print(f"✗ ERROR: Active object is not an armature")
            return None
    
    console_print(f"\n✓ Armature: {armature_obj.name}")
    
    # Find bones to dissolve
    bones_to_dissolve = get_bones_to_dissolve(armature_obj)
    
    if not bones_to_dissolve:
        console_print("\n⚠ No bones found in 2DELETE_* collections")
        console_print("  Run boney_crawler.py first to classify bones")
        return None
    
    console_print(f"✓ Found {len(bones_to_dissolve)} bones marked for deletion")
    
    # Show breakdown by collection
    by_collection = defaultdict(list)
    for bone_name, collection_name in bones_to_dissolve.items():
        by_collection[collection_name].append(bone_name)
    
    console_print("\nBones to dissolve by collection:")
    for collection_name in sorted(by_collection.keys()):
        console_print(f"  {collection_name}: {len(by_collection[collection_name])} bones")
    
    # Get affected meshes
    affected_meshes = get_affected_meshes(armature_obj)
    console_print(f"\n✓ Found {len(affected_meshes)} meshes parented to armature:")
    for mesh in affected_meshes:
        console_print(f"  - {mesh.name} ({len(mesh.vertex_groups)} vertex groups)")
    
    # Order bones for dissolution
    dissolution_order = get_dissolution_order(armature_obj, list(bones_to_dissolve.keys()))
    console_print(f"\n✓ Dissolution order calculated ({len(dissolution_order)} bones)")
    console_print("  Strategy: Leaf bones first, then parents")
    
    # Validate all bones have parents
    bones_without_parents = []
    for bone_name in dissolution_order:
        bone = armature_obj.data.bones.get(bone_name)
        if bone and not bone.parent:
            bones_without_parents.append(bone_name)
    
    if bones_without_parents:
        console_print(f"\n⚠ WARNING: {len(bones_without_parents)} root bones cannot be dissolved:")
        for bone_name in bones_without_parents:
            console_print(f"  - {bone_name}")
        console_print("  These will be skipped")
        
        # Remove from dissolution order
        dissolution_order = [b for b in dissolution_order if b not in bones_without_parents]
    
    console_print(f"\n{'='*80}")
    console_print(f"Starting dissolution of {len(dissolution_order)} bones...")
    console_print(f"{'='*80}\n")
    
    # Dissolve bones
    dissolution_results = []
    errors = []
    
    for i, bone_name in enumerate(dissolution_order, 1):
        console_print(f"[{i}/{len(dissolution_order)}] Dissolving: {bone_name}")
        
        stats = dissolve_bone(armature_obj, bone_name, affected_meshes, dry_run=dry_run)
        dissolution_results.append(stats)
        
        if stats['status'] == 'ERROR':
            errors.append(stats)
            console_print(f"  ✗ ERROR: {stats['error']}")
        else:
            console_print(f"  ✓ → {stats['parent_name']} "
                         f"({stats['total_vertices_transferred']} vertices, "
                         f"weight: {stats['total_weight_transferred']:.2f})")
            if stats['children_count'] > 0:
                console_print(f"    Reparented {stats['children_count']} children")
    
    # Generate report
    console_print(f"\n{'='*80}")
    console_print("DISSOLUTION SUMMARY")
    console_print(f"{'='*80}")
    
    successful = [s for s in dissolution_results if s['status'] == 'SUCCESS']
    
    console_print(f"Total bones processed: {len(dissolution_order)}")
    console_print(f"Successful dissolutions: {len(successful)}")
    console_print(f"Errors: {len(errors)}")
    console_print(f"Skipped (root bones): {len(bones_without_parents)}")
    
    total_vertices = sum(s['total_vertices_transferred'] for s in successful)
    total_weight = sum(s['total_weight_transferred'] for s in successful)
    
    console_print(f"\nTotal vertices affected: {total_vertices}")
    console_print(f"Total weight transferred: {total_weight:.2f}")
    
    # Meshes affected
    meshes_affected = set()
    for stats in successful:
        for mesh_info in stats['meshes_processed']:
            meshes_affected.add(mesh_info['mesh_name'])
    
    console_print(f"Meshes affected: {len(meshes_affected)}")
    
    if errors:
        console_print("\nERRORS:")
        for error in errors:
            console_print(f"  ✗ {error['bone_name']}: {error['error']}")
    
    if dry_run:
        console_print(f"\n{'='*80}")
        console_print("⚠ DRY RUN COMPLETE - No changes made")
        console_print("  Set DRY_RUN = False at top of script to actually delete bones")
    else:
        console_print(f"\n{'='*80}")
        console_print("🔥 DISSOLUTION COMPLETE - Changes applied")
        console_print("  Bones have been deleted and weights transferred")
    
    console_print(f"{'='*80}\n")
    
    # Save detailed report
    report = generate_dissolution_report(
        armature_obj, 
        dissolution_order, 
        dissolution_results, 
        bones_without_parents,
        affected_meshes,
        dry_run
    )
    
    text_name = f"BONEY_DISSOLVE_{armature_obj.name}"
    text_block = bpy.data.texts.get(text_name)
    
    if text_block:
        bpy.data.texts.remove(text_block)
    
    text_block = bpy.data.texts.new(text_name)
    text_block.write(report)
    
    console_print(f"✓ Detailed report saved to text datablock: '{text_name}'")
    
    return dissolution_results


def generate_dissolution_report(armature_obj, dissolution_order, results, 
                                skipped_bones, meshes, dry_run):
    """Generate detailed dissolution report."""
    lines = []
    
    lines.append("="*80)
    lines.append("BONEY DISSOLUTION REPORT")
    lines.append("="*80)
    lines.append(f"Armature: {armature_obj.name}")
    lines.append(f"Mode: {'DRY RUN (no changes made)' if dry_run else 'LIVE (bones deleted)'}")
    lines.append("")
    
    # Summary
    lines.append("SUMMARY")
    lines.append("-"*80)
    successful = [r for r in results if r['status'] == 'SUCCESS']
    errors = [r for r in results if r['status'] == 'ERROR']
    
    lines.append(f"Bones processed: {len(dissolution_order)}")
    lines.append(f"  Successful: {len(successful)}")
    lines.append(f"  Errors: {len(errors)}")
    lines.append(f"  Skipped (root): {len(skipped_bones)}")
    lines.append("")
    
    total_verts = sum(r['total_vertices_transferred'] for r in successful)
    total_weight = sum(r['total_weight_transferred'] for r in successful)
    
    lines.append(f"Total vertices affected: {total_verts}")
    lines.append(f"Total weight transferred: {total_weight:.2f}")
    lines.append("")
    
    # Meshes
    lines.append("MESHES AFFECTED:")
    mesh_stats = defaultdict(lambda: {'vertices': 0, 'weight': 0.0})
    
    for result in successful:
        for mesh_info in result['meshes_processed']:
            mesh_stats[mesh_info['mesh_name']]['vertices'] += mesh_info['vertices']
            mesh_stats[mesh_info['mesh_name']]['weight'] += mesh_info['weight']
    
    for mesh_name in sorted(mesh_stats.keys()):
        stats = mesh_stats[mesh_name]
        lines.append(f"  - {mesh_name}: {stats['vertices']} vertices, "
                    f"weight: {stats['weight']:.2f}")
    lines.append("")
    
    # Detailed results
    lines.append("DETAILED DISSOLUTION LOG")
    lines.append("-"*80)
    
    for i, result in enumerate(results, 1):
        if result['status'] == 'SUCCESS':
            lines.append(f"\n[{i}] {result['bone_name']} → {result['parent_name']} ✓")
            lines.append(f"    Children reparented: {result['children_count']}")
            lines.append(f"    Vertices transferred: {result['total_vertices_transferred']}")
            lines.append(f"    Total weight: {result['total_weight_transferred']:.2f}")
            
            if result['meshes_processed']:
                lines.append("    Meshes:")
                for mesh_info in result['meshes_processed']:
                    lines.append(f"      - {mesh_info['mesh_name']}: "
                               f"{mesh_info['vertices']} verts, "
                               f"weight: {mesh_info['weight']:.2f}")
        else:
            lines.append(f"\n[{i}] {result['bone_name']} ✗")
            lines.append(f"    ERROR: {result['error']}")
    
    if skipped_bones:
        lines.append("\n\nSKIPPED BONES (ROOT - NO PARENT)")
        lines.append("-"*80)
        for bone_name in sorted(skipped_bones):
            lines.append(f"  - {bone_name}")
    
    lines.append("\n" + "="*80)
    lines.append("END OF REPORT")
    lines.append("="*80)
    
    return "\n".join(lines)


# ============================================================================
# EXECUTION
# ============================================================================

if __name__ == "__main__":
    console_print("\n🔧 BONEY DISSOLVER loaded")
    console_print(f"   DRY_RUN = {DRY_RUN}")
    console_print("   Ready to execute...")
    
    # Run dissolver
    run_dissolver(dry_run=DRY_RUN)
