"""
BONEY - Armature Bone Crawler + Classifier
Crawls backwards from body mesh vertex groups to armature root.
Classifies bones based on rules file.
Run inside Blender 4.5+ Script Editor.

Author: Rafael + Amp
Version: 2.0 - Crawler + Classifier
"""

import bpy
import re
# noinspection PyUnusedImports
import sys
from collections import defaultdict

# ============================================================================
# CONFIGURATION - Edit these variables
# ============================================================================

USE_ACTIVE_ARMATURE = True
BODY_MESH_NAME = ""  # Will be set by user via popup
RULES_FILE_NAME = "boney_rules"  # Default text datablock name (can be overridden by user)
OUTPUT_TO_PYTHON_CONSOLE = True  # Redirect output to Blender's Python Console

# Globals to store user selections (persisted in blend file)
SELECTED_BODY_MESH = None
SELECTED_RULES_FILE = None

# ============================================================================
# CONSOLE OUTPUT REDIRECTION
# ============================================================================

def console_print(text):
    """Print to both system console AND Blender's Python Console."""
    # Always print to system console
    print(text)
    
    # Also write to Python Console if enabled
    if OUTPUT_TO_PYTHON_CONSOLE:
        # Find Python Console area and write to it
        for window in bpy.context.window_manager.windows:
            for area in window.screen.areas:
                if area.type == 'CONSOLE':
                    # Get the console's context
                    ctx = {
                        'window': window,
                        'screen': window.screen,
                        'area': area,
                    }
                    # Write to console
                    for region in area.regions:
                        if region.type == 'WINDOW':
                            ctx['region'] = region
                            break
                    
                    # Add text to console history
                    with bpy.context.temp_override(**ctx):
                        # Use console.scrollback_append to add text
                        for line in text.split('\n'):
                            bpy.ops.console.scrollback_append(text=line, type='OUTPUT')
                    break

# ============================================================================
# RULES PARSER
# ============================================================================

def parse_rules_file():
    """Parse boney_rules.py text datablock into classification rules."""
    rules_text = bpy.data.texts.get(RULES_FILE_NAME)
    
    if not rules_text:
        console_print(f"⚠ Rules file '{RULES_FILE_NAME}' not found in text datablocks")
        console_print("  Make sure to:")
        console_print("    1. Open boney_rules.py in Blender Text Editor")
        console_print("    2. Click text icon in header → 'Make Internal' (if linked)")
        console_print("    3. Text datablock name should be 'boney_rules' (without .py)")
        console_print("  Using built-in fallback defaults")
        return get_default_rules()
    
    console_print(f"✓ Found rules file '{RULES_FILE_NAME}', parsing...")
    
    rules = {
        'mask': {},
        'DELETE': {},
        'KEEP': {},
        'DELETE_override': set(),
        'DELETE_override_cascade': set(),
        'KEEP_override': set(),
        'KEEP_override_cascade': set(),
        'IGNORE': set(),
        'WEIGHT_THRESHOLD': 0.01,
        'PARSE_ORDER': ['mask', 'DELETE', 'KEEP']
    }
    
    current_section = None
    current_category = None
    current_search_method = 'anywhere'  # Default
    
    for line in rules_text.as_string().split('\n'):
        line_stripped = line.strip()
        
        # Skip empty lines and comments
        if not line_stripped or line_stripped.startswith('#'):
            continue
        # Skip visual separators (lines with only special chars and spaces)
        if all(c in '=/+|-| ' for c in line_stripped):
            continue
        
        # Detect section headers (marked with ///, |||, ===, +++)
        if '///' in line and 'DELETE_override_cascade' in line:
            current_section = 'DELETE_override_cascade'
            current_category = None
            continue
        elif '///' in line and 'DELETE_override' in line:
            current_section = 'DELETE_override'
            current_category = None
            continue
        elif '///' in line and 'KEEP_override_cascade' in line:
            current_section = 'KEEP_override_cascade'
            current_category = None
            continue
        elif '///' in line and 'KEEP_override' in line:
            current_section = 'KEEP_override'
            current_category = None
            continue
        elif '///' in line and 'IGNORE' in line:
            current_section = 'IGNORE'
            current_category = None
            continue
        elif '|||' in line and 'MASK' in line:
            current_section = 'mask'
            current_category = None
            continue
        elif '===' in line and 'DELETE' in line:
            current_section = 'DELETE'
            current_category = None
            continue
        elif '+++' in line and 'KEEP' in line:
            current_section = 'KEEP'
            current_category = None
            continue
        
        # Parse weight threshold
        if 'WEIGHT_THRESHOLD' in line and '=' in line:
            try:
                value = float(line.split('=')[1].strip())
                if value >= 0:
                    rules['WEIGHT_THRESHOLD'] = value
                else:
                    console_print(f"⚠ Invalid WEIGHT_THRESHOLD value '{value}' (must be >= 0), using default 0.01")
            except (ValueError, IndexError) as e:
                console_print(f"⚠ Failed to parse WEIGHT_THRESHOLD: {e}")
            continue
        
        # Parse parse order
        if 'PARSE_ORDER' in line and '=' in line:
            try:
                order_str = line.split('=')[1].strip()
                parse_order = [s.strip() for s in order_str.split(',')]
                # Validate parse order contains valid sections
                valid_sections = {'mask', 'DELETE', 'KEEP'}
                if all(s in valid_sections for s in parse_order):
                    rules['PARSE_ORDER'] = parse_order
                else:
                    invalid = [s for s in parse_order if s not in valid_sections]
                    console_print(f"⚠ Invalid PARSE_ORDER sections {invalid}, using default")
            except (ValueError, IndexError) as e:
                console_print(f"⚠ Failed to parse PARSE_ORDER: {e}")
            continue
        
        # Detect category within section (class X, search: Y |||/===/+++)
        if 'class ' in line and any(marker in line for marker in ['|||', '===', '+++']):
            # Extract category name and search method from same line
            match = re.search(r'class\s+(\w+)', line)
            if match:
                current_category = match.group(1)
                # Extract search method if present on same line
                search_match = re.search(r'search:\s*(\w+)', line)
                if search_match:
                    current_search_method = search_match.group(1)
                else:
                    current_search_method = 'anywhere'  # Default
            continue
        
        # Parse content based on current section
        if current_section in ['DELETE_override', 'DELETE_override_cascade', 'KEEP_override', 'KEEP_override_cascade', 'IGNORE']:
            # One bone name per line
            bone_name = line_stripped
            if bone_name:
                rules[current_section].add(bone_name)
        
        elif current_section in ['mask', 'DELETE', 'KEEP'] and current_category:
            # Comma-separated pattern list
            patterns = [p.strip() for p in line_stripped.split(',') if p.strip()]
            if patterns:
                if current_category not in rules[current_section]:
                    rules[current_section][current_category] = {
                        'patterns': [],
                        'search': current_search_method
                    }
                # Store reference to avoid type ambiguity
                config = rules[current_section][current_category]
                config['patterns'].extend(patterns)
    
    # Validate that we actually parsed something useful
    total_categories = len(rules['mask']) + len(rules['DELETE']) + len(rules['KEEP'])
    
    if total_categories == 0:
        console_print(f"⚠ Rules file '{RULES_FILE_NAME}' parsed but contains no valid classification rules")
        console_print("  Using built-in fallback defaults")
        return get_default_rules()
    
    console_print(f"✓ Successfully parsed {total_categories} rule categories from '{RULES_FILE_NAME}'")
    return rules


def get_default_rules():
    """Fallback rules if file not found."""
    return {
        'mask': {
            'mask': {'patterns': ['mask', 'visible', 'rigidity'], 'search': 'anywhere'}
        },
        'DELETE': {
            'controls': {'patterns': ['IK', 'FK', 'CTRL', 'Control', 'target', 'pole'], 'search': 'anywhere'},
            'blend': {'patterns': ['ORG_', 'MCH_', 'BLEND'], 'search': 'first'},
            'face': {'patterns': ['lip', 'eye', 'brow', 'cheek', 'nose', 'ear', 'jaw'], 'search': 'anywhere'},
            'ero': {'patterns': ['labia', 'genital', 'anus', 'vagina', 'penis'], 'search': 'anywhere'}
        },
        'KEEP': {
            'physbones': {'patterns': ['dyn', 'phys', 'hairStrand', 'spring', 'jiggle'], 'search': 'anywhere'},
            'structural': {'patterns': ['root', 'pelvis', 'spine', 'chest', 'torso'], 'search': 'anywhere'}
        },
        'DELETE_override': set(),
        'DELETE_override_cascade': set(),
        'KEEP_override': set(),
        'KEEP_override_cascade': set(),
        'IGNORE': set(),
        'WEIGHT_THRESHOLD': 0.01,
        'PARSE_ORDER': ['mask', 'DELETE', 'KEEP']
    }


def convert_wildcard_to_regex(pattern):
    """Convert BONEY wildcard pattern to regex.
    
    Wildcards:
        # = single digit (0-9)
        * = any characters (greedy)
        _ = punctuation-adjacent chars (., _, -, space)
        ? = any single character
    
    Example:
        bone_# → bone_[0-9]
        *Twist → .*Twist
        hand_*_l → hand_[._\- ]*_l
    """
    import re
    
    # Escape regex special chars EXCEPT our wildcards
    escaped = pattern
    for char in r'\.[]{}()+|^$':
        escaped = escaped.replace(char, '\\' + char)
    
    # Replace wildcards with regex equivalents
    escaped = escaped.replace('#', '[0-9]')
    escaped = escaped.replace('*', '.*')
    escaped = escaped.replace('_', r'[._\-\s]')  # Underscore, dot, dash, space
    escaped = escaped.replace('?', '.')
    
    return escaped


def matches_pattern(bone_name, pattern, search_method):
    """Check if bone name matches pattern based on search method.
    
    Supports wildcards:
        # = digit, * = any chars, _ = punctuation, ? = any single char
    """
    bone_lower = bone_name.lower()
    pattern_lower = pattern.lower()
    
    # Convert wildcard pattern to regex
    regex_pattern = convert_wildcard_to_regex(pattern_lower)
    
    if search_method == 'anywhere':
        # Pattern can appear anywhere in bone name
        return bool(re.search(regex_pattern, bone_lower))
    elif search_method == 'first':
        # Pattern must be at start
        return bool(re.match(regex_pattern, bone_lower))
    else:
        return bool(re.search(regex_pattern, bone_lower))  # Default to anywhere


def classify_bone(bone_name, bone_info, rules):
    """Classify a single bone based on rules."""
    # Check overrides first
    if bone_name in rules['DELETE_override']:
        return '2DELETE_override'
    if bone_name in rules['KEEP_override']:
        return '2KEEP_override'
    
    # Parse in order defined by PARSE_ORDER
    for section in rules.get('PARSE_ORDER', ['mask', 'DELETE', 'KEEP']):
        if section not in rules:
            continue
        
        section_data = rules[section]
        if not isinstance(section_data, dict):
            continue
        
        for category, config in section_data.items():
            # Validate config structure
            if not isinstance(config, dict):
                continue
            if 'patterns' not in config or 'search' not in config:
                continue
            
            patterns = config['patterns']
            search_method = config['search']
            
            for pattern in patterns:
                if matches_pattern(bone_name, pattern, search_method):
                    # Determine prefix based on section
                    if section == 'mask':
                        return f'2IGNORE_{category}'
                    elif section == 'DELETE':
                        return f'2DELETE_{category}'
                    elif section == 'KEEP':
                        return f'2KEEP_{category}'
    
    # Default classification based on crawl position + deform flag
    # All bones here were found via backwards crawl from weighted vertex groups
    # Therefore they're either deform bones or structural parents
    if bone_info.get('use_deform', False):
        return '2KEEP_deform'
    else:
        return '2KEEP_structural'


def assign_bones_to_collections(armature_obj, classifications):
    """
    Create bone collections and assign bones to them.
    Returns dict of collection_name -> bone_count.
    """
    # Group bones by classification
    bones_by_classification = defaultdict(list)
    for bone_name, classification in classifications.items():
        bones_by_classification[classification].append(bone_name)
    
    collection_assignments = {}
    
    # Create collections and assign bones
    for collection_name in sorted(bones_by_classification.keys()):
        bone_names = bones_by_classification[collection_name]
        
        # Get or create collection
        bcoll = armature_obj.data.collections.get(collection_name)
        if not bcoll:
            bcoll = armature_obj.data.collections.new(name=collection_name)
            console_print(f"  Created collection: {collection_name}")
        else:
            # Clear existing assignments (in case re-running)
            for bone in list(bcoll.bones):
                bcoll.unassign(bone)
            console_print(f"  Reusing collection: {collection_name}")
        
        # Assign bones to collection
        for bone_name in bone_names:
            bone = armature_obj.data.bones.get(bone_name)
            if bone:
                bcoll.assign(bone)
        
        collection_assignments[collection_name] = len(bone_names)
        console_print(f"    → Assigned {len(bone_names)} bones")
    
    return collection_assignments


# ============================================================================
# MAIN CRAWLER
# ============================================================================

def get_armature():
    """Get armature from active selection or scene."""
    if USE_ACTIVE_ARMATURE:
        obj = bpy.context.active_object
        if obj and obj.type == 'ARMATURE':
            return obj
        else:
            raise ValueError(f"Active object is not an armature. Selected: {obj.type if obj else 'None'}")
    else:
        raise NotImplementedError("Manual armature selection not yet implemented")


def get_body_mesh(armature):
    """Get body mesh by name."""
    mesh_obj = bpy.data.objects.get(BODY_MESH_NAME)
    
    if not mesh_obj:
        raise ValueError(f"Mesh '{BODY_MESH_NAME}' not found in scene")
    
    if mesh_obj.type != 'MESH':
        raise ValueError(f"Object '{BODY_MESH_NAME}' is not a mesh (type: {mesh_obj.type})")
    
    if not mesh_obj.vertex_groups:
        raise ValueError(f"Mesh '{BODY_MESH_NAME}' has no vertex groups")
    
    return mesh_obj


def calculate_vertex_group_total_weight(mesh_obj, vg_name):
    """Calculate sum of all weights in a vertex group."""
    total_weight = 0.0
    vg = mesh_obj.vertex_groups.get(vg_name)
    
    if not vg:
        return 0.0
    
    # Defensive: ensure mesh has vertices
    if not hasattr(mesh_obj, 'data') or not hasattr(mesh_obj.data, 'vertices'):
        console_print(f"  ⚠ WARNING: Mesh object has no vertices data")
        return 0.0
    
    for vertex in mesh_obj.data.vertices:
        try:
            weight = vg.weight(vertex.index)
            total_weight += weight
        except RuntimeError:
            # Vertex not in group - expected, skip silently
            pass
        except (AttributeError, TypeError) as e:
            console_print(f"  ⚠ WARNING: Error accessing vertex {vertex.index}: {e}")
            break
    
    return total_weight




def find_all_descendants(bone_name, bone_data):
    """Find all descendants (children, grandchildren, etc.) of a bone."""
    descendants = []
    
    # Find direct children
    for potential_child_name, potential_child_info in bone_data.items():
        if potential_child_info.get('parent') == bone_name:
            descendants.append(potential_child_name)
            # Recursively find their children
            descendants.extend(find_all_descendants(potential_child_name, bone_data))
    
    return descendants

def crawl_to_root(bone, armature, visited=None):
    """
    Crawl from bone to root, collecting parent chain.
    
    Blender bone hierarchy is a TREE (each bone has max 1 parent).
    Path from any bone to root is deterministic and unique.
    
    Returns:
        chain: List of NEW bones discovered (stops at first already-visited bone)
        visited: Updated set of all bones seen across all crawls
    """
    if visited is None:
        visited = set()
    
    chain = []
    current = bone
    max_iterations = 1000  # Safety: prevent infinite loops (impossible in valid tree)
    iteration = 0
    stopped_at_visited = None
    
    while current and iteration < max_iterations:
        # Optimization: Stop if we hit previously-crawled ancestry
        # This is SAFE because bone hierarchy is a tree (one parent only)
        if current.name in visited:
            stopped_at_visited = current.name
            break
        
        visited.add(current.name)
        
        # Defensive: ensure bone has expected attributes
        try:
            bone_info = {
                'name': current.name,
                'use_deform': getattr(current, 'use_deform', False),
                'parent': current.parent.name if current.parent else None,
                'children_count': len(current.children) if hasattr(current, 'children') else 0
            }
            chain.append(bone_info)
        except AttributeError as e:
            console_print(f"  ⚠ WARNING: Bone '{current.name}' missing expected attributes: {e}")
            break
        
        current = current.parent
        iteration += 1
    
    if iteration >= max_iterations:
        console_print(f"  ⚠ WARNING: Crawl terminated after {max_iterations} iterations (circular parent ref detected!)")
    
    return chain, visited, stopped_at_visited


def run_crawler():
    """Main crawler execution."""
    console_print("\n" + "="*80)
    console_print("BONEY CRAWLER + CLASSIFIER - Starting...")
    console_print("="*80)
    
    # Parse rules
    console_print("\nLoading classification rules...")
    rules = parse_rules_file()
    console_print(f"✓ Rules loaded (DELETE: {len(rules['DELETE'])} categories, KEEP: {len(rules['KEEP'])} categories)")
    console_print(f"  Weight threshold: {rules['WEIGHT_THRESHOLD']}")
    console_print(f"  Manual overrides: {len(rules['DELETE_override']) + len(rules['KEEP_override'])} bones")
    console_print(f"  Ignored vertex groups: {len(rules['IGNORE'])}")
    
    # Get armature
    try:
        armature_obj = get_armature()
        console_print(f"\n✓ Armature: {armature_obj.name}")
    except ValueError as e:
        console_print(f"✗ ERROR: {e}")
        return None
    
    # Get body mesh
    try:
        body_mesh = get_body_mesh(armature_obj)
        console_print(f"✓ Body Mesh: {body_mesh.name} ({len(body_mesh.vertex_groups)} vertex groups)")
    except ValueError as e:
        console_print(f"✗ ERROR: {e}")
        return None
    
    # Crawl from vertex groups
    console_print(f"\nCrawling vertex groups (weight threshold: {rules['WEIGHT_THRESHOLD']})...")
    
    bone_data = {}
    all_bones_found = set()
    vertex_group_stats = []
    global_visited = set()
    
    armature = armature_obj.data
    
    for vg in body_mesh.vertex_groups:
        vg_name = vg.name
        
        # Check if ignored
        if vg_name in rules['IGNORE']:
            vertex_group_stats.append({
                'name': vg_name,
                'total_weight': 0,
                'status': 'IGNORED'
            })
            continue
        
        # Calculate total weight
        total_weight = calculate_vertex_group_total_weight(body_mesh, vg_name)
        
        # Check threshold
        if total_weight < rules['WEIGHT_THRESHOLD']:
            vertex_group_stats.append({
                'name': vg_name,
                'total_weight': total_weight,
                'status': 'SKIPPED_LOW_WEIGHT'
            })
            continue
        
        # Try to find corresponding bone
        bone = armature.bones.get(vg_name)
        
        if not bone:
            vertex_group_stats.append({
                'name': vg_name,
                'total_weight': total_weight,
                'status': 'NO_BONE_MATCH'
            })
            console_print(f"  ⚠ Vertex group '{vg_name}' has no matching bone (weight: {total_weight:.2f})")
            continue
        
        # Crawl to root
        try:
            chain, global_visited, stopped_at = crawl_to_root(bone, armature, global_visited)
            
            vertex_group_stats.append({
                'name': vg_name,
                'total_weight': total_weight,
                'status': 'CRAWLED',
                'chain_length': len(chain)
            })
            
            # Store bone data
            for bone_info in chain:
                bone_name = bone_info['name']
                all_bones_found.add(bone_name)
                
                if bone_name not in bone_data:
                    bone_data[bone_name] = bone_info
            
            # Detailed logging
            if stopped_at:
                console_print(f"  ✓ '{vg_name}' → {len(chain)} new bones (stopped at '{stopped_at}', already crawled)")
            else:
                console_print(f"  ✓ '{vg_name}' → {len(chain)} bones to root (weight: {total_weight:.2f})")
            
        except Exception as e:
            vertex_group_stats.append({
                'name': vg_name,
                'total_weight': total_weight,
                'status': 'ERROR',
                'error': str(e)
            })
            console_print(f"  ✗ ERROR crawling '{vg_name}': {e}")
    
    # Classify discovered bones
    console_print(f"\nClassifying {len(all_bones_found)} discovered bones...")
    classifications = {}
    for bone_name in all_bones_found:
        # Defensive: ensure bone exists in bone_data
        if bone_name not in bone_data:
            console_print(f"  ⚠ WARNING: Bone '{bone_name}' in all_bones_found but not in bone_data, skipping")
            continue
        
        bone_info = bone_data[bone_name]
        classification = classify_bone(bone_name, bone_info, rules)
        classifications[bone_name] = classification
    
    # Find undiscovered bones (not connected to any vertex group)
    console_print(f"\nFinding undiscovered bones...")
    total_armature_bones = set(bone.name for bone in armature.bones)
    undiscovered_bones = total_armature_bones - all_bones_found
    
    console_print(f"  Total bones in armature: {len(total_armature_bones)}")
    console_print(f"  Discovered (connected to mesh): {len(all_bones_found)}")
    console_print(f"  Undiscovered (orphaned/unused): {len(undiscovered_bones)}")
    
    # Classify undiscovered bones
    if undiscovered_bones:
        console_print(f"\nClassifying {len(undiscovered_bones)} undiscovered bones...")
        for bone_name in undiscovered_bones:
            bone = armature.bones.get(bone_name)
            if not bone:
                continue
            
            # Create bone info for classification
            bone_info = {
                'name': bone.name,
                'use_deform': bone.use_deform,
                'parent': bone.parent.name if bone.parent else None,
                'children_count': len(bone.children)
            }
            
            # Store in bone_data for reporting
            bone_data[bone_name] = bone_info
            
            # Classify - but mark as undiscovered
            classification = classify_bone(bone_name, bone_info, rules)
            
            # Override: if it doesn't match any rule and has no deform, mark as nondeformer
            if classification in ['2KEEP_deform', '2KEEP_structural']:
                if not bone.use_deform:
                    classification = '2DELETE_nondeformers'
            
            classifications[bone_name] = classification
        
        console_print(f"  ✓ Classified {len(undiscovered_bones)} undiscovered bones")

    # Cascade DELETE_override_cascade to all children (nuclear option)
    if rules['DELETE_override_cascade']:
        console_print(f"\nApplying cascade delete for override bones...")
        delete_cascade_count = 0
        for bone_name in rules['DELETE_override_cascade']:
            if bone_name in bone_data:
                # Find all descendants of this bone
                descendants = find_all_descendants(bone_name, bone_data)
                for desc in descendants:
                    if desc in classifications:
                        old_class = classifications[desc]
                        classifications[desc] = '2DELETE_override_cascade'
                        delete_cascade_count += 1
                        console_print(f"  {desc}: {old_class} → 2DELETE_override_cascade (parent: {bone_name})")
        console_print(f"  ✓ Cascaded DELETE to {delete_cascade_count} child bones")
    
    # Cascade KEEP_override_cascade to all children
    if rules['KEEP_override_cascade']:
        console_print(f"\nApplying cascade keep for override bones...")
        keep_cascade_count = 0
        for bone_name in rules['KEEP_override_cascade']:
            if bone_name in bone_data:
                # Find all descendants of this bone
                descendants = find_all_descendants(bone_name, bone_data)
                for desc in descendants:
                    if desc in classifications:
                        old_class = classifications[desc]
                        classifications[desc] = '2KEEP_override_cascade'
                        keep_cascade_count += 1
                        console_print(f"  {desc}: {old_class} → 2KEEP_override_cascade (parent: {bone_name})")
        console_print(f"  ✓ Cascaded KEEP to {keep_cascade_count} child bones")
    
    # Count classifications
    classification_counts = defaultdict(int)
    for classification in classifications.values():
        classification_counts[classification] += 1
    
    console_print("\nClassification Results:")
    for classification, count in sorted(classification_counts.items()):
        console_print(f"  {classification}: {count} bones")
    
    # Create bone collections and assign bones
    console_print("\nCreating bone collections...")
    collection_assignments = assign_bones_to_collections(armature_obj, classifications)
    console_print(f"✓ Created {len(collection_assignments)} bone collections")
    
    # Generate report (use ALL classified bones, not just discovered)
    all_classified_bones = set(classifications.keys())
    report = generate_report(armature_obj, body_mesh, bone_data, vertex_group_stats, 
                            all_classified_bones, classifications, rules)
    
    # Save to text datablock
    text_name = f"BONEY_CRAWL_{armature_obj.name}"
    text_block = bpy.data.texts.get(text_name)
    
    if text_block:
        bpy.data.texts.remove(text_block)
    
    text_block = bpy.data.texts.new(text_name)
    text_block.write(report)
    
    console_print(f"\n✓ Report saved to text datablock: '{text_name}'")
    console_print("="*80)
    
    return report


def build_tree_lines(bone_data, bone_names, indent_char='  '):
    """Build hierarchical tree representation of bones."""
    # Find root bones (no parent or parent not in set)
    roots = []
    children_map = {}
    
    for bone_name in bone_names:
        if bone_name not in bone_data:
            continue
        info = bone_data[bone_name]
        parent = info.get('parent')
        
        if not parent or parent not in bone_names:
            roots.append(bone_name)
        else:
            if parent not in children_map:
                children_map[parent] = []
            children_map[parent].append(bone_name)
    
    # Calculate total descendants (recursive) for each bone
    descendant_count = {}
    def count_descendants(bone_name):
        if bone_name in descendant_count:
            return descendant_count[bone_name]
        
        children = children_map.get(bone_name, [])
        total = len(children)  # Direct children
        for child in children:
            total += count_descendants(child)  # Plus all their descendants
        
        descendant_count[bone_name] = total
        return total
    
    # Pre-calculate for all bones
    for bone_name in bone_names:
        if bone_name in bone_data:
            count_descendants(bone_name)
    
    # Sort function: fewest total descendants first, then deform, then alphabetically
    def sort_bones(bone_list):
        def sort_key(bone_name):
            num_descendants = descendant_count.get(bone_name, 0)
            deform = bone_data.get(bone_name, {}).get('use_deform', False)
            return (num_descendants, not deform, bone_name.lower())  # Least descendants first
        return sorted(bone_list, key=sort_key)
    
    # Recursively build tree lines
    def render_bone(bone_name, depth=0):
        lines = []
        indent = indent_char * depth
        deform = bone_data.get(bone_name, {}).get('use_deform', False)
        mark = '✓' if deform else '○'
        lines.append(f"{indent}{mark} {bone_name}")
        
        # Render children in sorted order (deform first)
        if bone_name in children_map:
            for child in sort_bones(children_map[bone_name]):
                lines.extend(render_bone(child, depth + 1))
        
        return lines
    
    all_lines = []
    for root in sort_bones(roots):
        all_lines.extend(render_bone(root, 0))
    
    return all_lines


def build_reparented_structure(bone_data, bone_names):
    """Build reparented structure: new parent-child relationships after pruning.
    
    Returns:
        (new_parent_map, children_map, roots)
        - new_parent_map: dict[bone_name] -> new_parent_name (or None for roots)
        - children_map: dict[parent_name] -> list[child_names]
        - roots: list of root bone names
    """
    kept_bones = set(bone_names)
    
    # Build new parent mapping: for each kept bone, find its new parent
    new_parent_map = {}
    for bone_name in bone_names:
        if bone_name not in bone_data:
            continue
        
        # Walk up parent chain to find nearest kept ancestor
        current = bone_data[bone_name].get('parent')
        while current:
            if current in kept_bones:
                new_parent_map[bone_name] = current
                break
            # Parent not kept, keep walking up
            if current in bone_data:
                current = bone_data[current].get('parent')
            else:
                break
        
        # If no kept parent found, this is a root
        if bone_name not in new_parent_map:
            new_parent_map[bone_name] = None
    
    # Build children map from new parent relationships
    roots = []
    children_map = {}
    
    for bone_name, parent in new_parent_map.items():
        if parent is None:
            roots.append(bone_name)
        else:
            if parent not in children_map:
                children_map[parent] = []
            children_map[parent].append(bone_name)
    
    return new_parent_map, children_map, roots


def build_reparented_tree_lines(bone_data, bone_names, indent_char='  '):
    """Build tree showing actual parent-child relationships after pruning.
    
    When intermediate bones are deleted, children are reparented to the nearest
    kept ancestor, creating the actual hierarchy that would exist in the pruned rig.
    """
    # Build reparented structure
    new_parent_map, children_map, roots = build_reparented_structure(bone_data, bone_names)
    
    # Calculate total descendants (recursive) in the NEW reparented structure
    descendant_count = {}
    def count_descendants(bone_name):
        if bone_name in descendant_count:
            return descendant_count[bone_name]
        
        children = children_map.get(bone_name, [])
        total = len(children)  # Direct children
        for child in children:
            total += count_descendants(child)  # Plus all their descendants
        
        descendant_count[bone_name] = total
        return total
    
    # Pre-calculate for all bones in the reparented structure
    for bone_name in bone_names:
        count_descendants(bone_name)
    
    # Sort function: fewest total descendants first, then deform, then alphabetically
    def sort_bones(bone_list):
        def sort_key(bone_name):
            num_descendants = descendant_count.get(bone_name, 0)
            deform = bone_data.get(bone_name, {}).get('use_deform', False)
            return (num_descendants, not deform, bone_name.lower())  # Least descendants first
        return sorted(bone_list, key=sort_key)
    
    # Recursively render tree
    def render_bone(bone_name, depth=0):
        lines = []
        indent = indent_char * depth
        deform = bone_data.get(bone_name, {}).get('use_deform', False)
        mark = '✓' if deform else '○'
        lines.append(f"{indent}{mark} {bone_name}")
        
        if bone_name in children_map:
            for child in sort_bones(children_map[bone_name]):
                lines.extend(render_bone(child, depth + 1))
        
        return lines
    
    all_lines = []
    for root in sort_bones(roots):
        all_lines.extend(render_bone(root, 0))
    
    return all_lines


def build_aligned_pruned_view(total_tree_lines, bone_data, kept_bones, reparented_indent_map, indent_char='  '):
    """Build aligned view: show kept bones at same line position as total tree, but with reparented indent.
    
    Args:
        total_tree_lines: Lines from the total armature tree
        bone_data: Bone information dictionary
        kept_bones: Set of bone names to keep
        reparented_indent_map: Dict mapping bone_name -> indent_depth after reparenting
        indent_char: Character(s) to use for indentation
    
    Returns:
        List of strings, one per line in total_tree_lines (empty string if bone not kept)
    """
    aligned_lines = []
    
    for line in total_tree_lines:
        # Extract bone name from line
        stripped = line.lstrip(' ')
        if len(stripped) > 2:
            bone_name = stripped[2:].strip()  # Skip mark + space
            
            if bone_name in kept_bones:
                # Show bone with its reparented indent
                indent_depth = reparented_indent_map.get(bone_name, 0)
                indent = indent_char * indent_depth
                deform = bone_data.get(bone_name, {}).get('use_deform', False)
                mark = '✓' if deform else '○'
                aligned_lines.append(f"{indent}{mark} {bone_name}")
            else:
                # Bone not kept, show blank line
                aligned_lines.append("")
        else:
            aligned_lines.append("")
    
    return aligned_lines


def calculate_reparented_depths(bone_data, kept_bones):
    """Calculate the depth of each kept bone after reparenting.
    
    Returns:
        Dict mapping bone_name -> depth (0 for roots)
    """
    kept_set = set(kept_bones)
    depth_map = {}
    
    def calculate_depth(bone_name):
        if bone_name in depth_map:
            return depth_map[bone_name]
        
        if bone_name not in bone_data:
            depth_map[bone_name] = 0
            return 0
        
        # Find nearest kept ancestor
        parent = bone_data[bone_name].get('parent')
        while parent:
            if parent in kept_set:
                # Parent is kept, depth is parent's depth + 1
                depth_map[bone_name] = calculate_depth(parent) + 1
                return depth_map[bone_name]
            # Parent not kept, keep walking up
            if parent in bone_data:
                parent = bone_data[parent].get('parent')
            else:
                break
        
        # No kept parent found, this is a root
        depth_map[bone_name] = 0
        return 0
    
    for bone_name in kept_bones:
        calculate_depth(bone_name)
    
    return depth_map


def generate_report(armature_obj, body_mesh, bone_data, vg_stats, all_bones, classifications, rules):
    """Generate detailed text report."""
    lines = []
    
    lines.append("="*80)
    lines.append("BONEY CRAWLER + CLASSIFIER REPORT")
    lines.append("="*80)
    lines.append(f"Armature: {armature_obj.name}")
    lines.append(f"Body Mesh: {body_mesh.name}")
    lines.append(f"Weight Threshold: {rules['WEIGHT_THRESHOLD']}")
    lines.append("")
    
    # Summary
    lines.append("SUMMARY")
    lines.append("-"*80)
    lines.append(f"Total Vertex Groups Analyzed: {len(vg_stats)}")
    
    crawled = [s for s in vg_stats if s['status'] == 'CRAWLED']
    skipped = [s for s in vg_stats if s['status'] == 'SKIPPED_LOW_WEIGHT']
    ignored = [s for s in vg_stats if s['status'] == 'IGNORED']
    no_match = [s for s in vg_stats if s['status'] == 'NO_BONE_MATCH']
    errors = [s for s in vg_stats if s['status'] == 'ERROR']
    
    lines.append(f"  Crawled Successfully: {len(crawled)}")
    lines.append(f"  Skipped (Low Weight): {len(skipped)}")
    lines.append(f"  Ignored (Rules): {len(ignored)}")
    lines.append(f"  No Bone Match: {len(no_match)}")
    lines.append(f"  Errors: {len(errors)}")
    lines.append("")
    lines.append(f"Total Unique Bones Found: {len(all_bones)}")
    lines.append(f"Total Bones in Armature: {len(armature_obj.data.bones)}")
    lines.append("")
    
    # Classification breakdown
    lines.append("CLASSIFICATION BREAKDOWN")
    lines.append("-"*80)
    
    # Group by classification
    classified_bones = defaultdict(list)
    for bone_name, classification in classifications.items():
        classified_bones[classification].append(bone_name)
    
    # DELETE section
    delete_total = 0
    lines.append("DELETE CANDIDATES:")
    for classification in sorted(classified_bones.keys()):
        if classification.startswith('2DELETE'):
            count = len(classified_bones[classification])
            delete_total += count
            lines.append(f"  {classification}: {count} bones")
    lines.append(f"  TOTAL DELETE: {delete_total} bones")
    lines.append("")
    
    # KEEP section
    keep_total = 0
    lines.append("KEEP:")
    for classification in sorted(classified_bones.keys()):
        if classification.startswith('2KEEP'):
            count = len(classified_bones[classification])
            keep_total += count
            lines.append(f"  {classification}: {count} bones")
    lines.append(f"  TOTAL KEEP: {keep_total} bones")
    lines.append("")
    
    # Analysis
    lines.append(f"TARGET: 150 bones")
    lines.append(f"CURRENT KEEP: {keep_total} bones")
    if keep_total > 150:
        lines.append(f"OVER BY: {keep_total - 150} bones ⚠")
    else:
        lines.append(f"UNDER BY: {150 - keep_total} bones ✓")
    lines.append("")
    
    # Detailed bone list by classification
    lines.append("DETAILED BONE LIST BY CLASSIFICATION")
    lines.append("-"*80)
    
    # Calculate max bone name length for clean alignment
    max_name_length = max((len(name) for name in all_bones), default=20)
    gap = 2  # Space between name and parent
    name_width = max_name_length + gap
    
    for classification in sorted(classified_bones.keys()):
        lines.append(f"\n--- {classification} ({len(classified_bones[classification])} bones) ---")
        for bone_name in sorted(classified_bones[classification]):
            # Defensive: ensure bone exists in bone_data
            if bone_name not in bone_data:
                lines.append(f"  ? {bone_name:<{name_width}s} [DATA MISSING]")
                continue
            
            info = bone_data[bone_name]
            deform_mark = "✓" if info.get('use_deform', False) else "○"
            parent_info = f"→ {info['parent']}" if info.get('parent') else "[ROOT]"
            lines.append(f"  {deform_mark} {bone_name:<{name_width}s} {parent_info}")
    
    lines.append("")
    
    # Vertex group issues
    if no_match:
        lines.append("VERTEX GROUPS WITH NO BONE MATCH:")
        for vg in no_match:
            lines.append(f"  • {vg['name']} (weight: {vg['total_weight']:.2f})")
        lines.append("")
    
    if errors:
        lines.append("ERRORS DURING CRAWLING:")
        for vg in errors:
            lines.append(f"  • {vg['name']}: {vg.get('error', 'Unknown error')}")
        lines.append("")
    
    # Collect KEEP bones
    keep_bones = set()
    for bone_name, classification in classifications.items():
        if classification.startswith('2KEEP'):
            keep_bones.add(bone_name)
    
    # === COMPARISON 1: DISCOVERED vs PRUNED ===
    lines.append("="*80)
    lines.append("TREE COMPARISON 1: DISCOVERED vs PRUNED")
    lines.append("="*80)
    
    # Build tree for all discovered bones (original structure)
    discovered_tree = build_tree_lines(bone_data, all_bones, indent_char='  ')
    
    # Build pruned tree using REPARENTED structure (shows actual final hierarchy)
    pruned_tree = build_reparented_tree_lines(bone_data, keep_bones, indent_char='  ')
    
    # Calculate column width based on longest line in discovered tree
    col_width_1 = max(len(line) for line in discovered_tree) if discovered_tree else 40
    col_width_1 = max(col_width_1, 40)  # Minimum width
    
    lines.append("")
    lines.append(f"{'DISCOVERED (crawled)':<{col_width_1}} | PRUNED (reparented)")
    lines.append(f"{'-'*col_width_1}-+-{'-'*col_width_1}")
    
    max_rows = max(len(discovered_tree), len(pruned_tree))
    for i in range(max_rows):
        left = discovered_tree[i] if i < len(discovered_tree) else ""
        right = pruned_tree[i] if i < len(pruned_tree) else ""
        lines.append(f"{left:<{col_width_1}} | {right}")
    
    lines.append("")
    lines.append(f"Discovered bones: {len(all_bones)}")
    lines.append(f"Pruned bones: {len(keep_bones)}")
    lines.append(f"Reduction: {len(all_bones) - len(keep_bones)} bones ({100 * (len(all_bones) - len(keep_bones)) / len(all_bones):.1f}%)")
    
    # === COMPARISON 2: TOTAL ARMATURE vs PRUNED (aligned with holes) ===
    lines.append("")
    lines.append("="*80)
    lines.append("TREE COMPARISON 2: TOTAL ARMATURE vs PRUNED (aligned)")
    lines.append("="*80)
    
    # Build complete armature bone data (all bones, not just discovered)
    total_bone_data = {}
    total_bones = set()
    for bone in armature_obj.data.bones:
        total_bones.add(bone.name)
        if bone.name not in total_bone_data:
            total_bone_data[bone.name] = {
                'name': bone.name,
                'use_deform': bone.use_deform,
                'parent': bone.parent.name if bone.parent else None,
                'children_count': len(bone.children)
            }
    
    # Build tree for total armature
    total_tree = build_tree_lines(total_bone_data, total_bones, indent_char='  ')
    
    # Calculate reparented depths for kept bones
    reparented_depths = calculate_reparented_depths(total_bone_data, keep_bones)
    
    # Build aligned pruned view (holes for deleted bones, reparented indent for kept)
    aligned_pruned = build_aligned_pruned_view(total_tree, total_bone_data, keep_bones, reparented_depths, indent_char='  ')
    
    # Calculate column width based on longest line in total tree
    col_width_2 = max(len(line) for line in total_tree) if total_tree else 40
    col_width_2 = max(col_width_2, 40)  # Minimum width
    
    lines.append("")
    lines.append(f"{'TOTAL ARMATURE (all bones)':<{col_width_2}} | PRUNED (aligned, reparented indent)")
    lines.append(f"{'-'*col_width_2}-+-{'-'*col_width_2}")
    
    # Side-by-side display (always same length)
    for i in range(len(total_tree)):
        left = total_tree[i]
        right = aligned_pruned[i]
        lines.append(f"{left:<{col_width_2}} | {right}")
    
    lines.append("")
    lines.append(f"Total armature bones: {len(total_bones)}")
    lines.append(f"Pruned bones: {len(keep_bones)}")
    lines.append(f"Overall reduction: {len(total_bones) - len(keep_bones)} bones ({100 * (len(total_bones) - len(keep_bones)) / len(total_bones):.1f}%)")
    
    lines.append("")
    lines.append("="*80)
    lines.append("END OF REPORT")
    lines.append("="*80)
    
    return "\n".join(lines)


# ============================================================================
# BLENDER UI - Modal Popup for Mesh Selection
# ============================================================================







class BONEY_OT_select_mesh(bpy.types.Operator):
    """Select body mesh from armature children"""
    bl_idname = "boney.select_mesh"
    bl_label = "Select Body Mesh"
    bl_options = {'REGISTER', 'UNDO'}
    
    mesh_name: bpy.props.StringProperty()
    
    def execute(self, context):
        global SELECTED_BODY_MESH
        SELECTED_BODY_MESH = self.mesh_name
        console_print(f"\n{'='*80}")
        console_print(f"Selected body mesh: {self.mesh_name}")
        console_print(f"{'='*80}")
        
        # Run crawler with selected mesh
        global BODY_MESH_NAME
        BODY_MESH_NAME = self.mesh_name
        run_crawler()
        return {'FINISHED'}


class BONEY_OT_show_mesh_selector(bpy.types.Operator):
    """Show popup to select body mesh"""
    bl_idname = "boney.show_mesh_selector"
    bl_label = "BONEY: Select Body Mesh"
    bl_options = {'REGISTER'}
    
    # Class variables to store enumeration data
    _armature_name = ""
    _suggested_mesh = ""
    _mesh_items = []
    
    def get_mesh_items(self, context):
        """Dynamic enum items - returns cached list"""
        return BONEY_OT_show_mesh_selector._mesh_items
    
    mesh_name: bpy.props.EnumProperty(
        name="Body Mesh",
        description="Select the body mesh to analyze",
        items=get_mesh_items
    )
    
    def invoke(self, context, event):
        console_print("\n--- Enumerating meshes (BEFORE modal spawn) ---")
        
        # Get active armature
        armature_obj = context.active_object
        if not armature_obj or armature_obj.type != 'ARMATURE':
            console_print("✗ ERROR: Please select an armature first")
            self.report({'ERROR'}, "Please select an armature first")
            return {'CANCELLED'}
        
        console_print(f"✓ Armature: {armature_obj.name}")
        
        # Find all meshes parented to this armature
        parented_meshes = []
        for obj in bpy.data.objects:
            if obj.type == 'MESH' and obj.parent == armature_obj:
                parented_meshes.append(obj)
                console_print(f"  - Found mesh: {obj.name} ({len(obj.vertex_groups)} VGs)")
        
        if not parented_meshes:
            console_print(f"✗ ERROR: No meshes found parented to armature '{armature_obj.name}'")
            self.report({'ERROR'}, f"No meshes found parented to armature '{armature_obj.name}'")
            return {'CANCELLED'}
        
        console_print(f"✓ Total meshes found: {len(parented_meshes)}")
        
        # Auto-detect "body" mesh (case-insensitive)
        suggested = None
        for mesh in parented_meshes:
            if 'body' in mesh.name.lower():
                suggested = mesh.name
                break
        
        # If no "body" found, pick mesh with most vertex groups
        if not suggested:
            suggested = max(parented_meshes, key=lambda m: len(m.vertex_groups)).name
        
        console_print(f"✓ Suggested mesh: {suggested}")
        
        # Store in CLASS variables (accessed by get_mesh_items and draw)
        BONEY_OT_show_mesh_selector._armature_name = armature_obj.name
        BONEY_OT_show_mesh_selector._suggested_mesh = suggested
        BONEY_OT_show_mesh_selector._mesh_items = [
            (mesh.name, mesh.name, f"{len(mesh.vertex_groups)} vertex groups")
            for mesh in sorted(parented_meshes, key=lambda m: m.name)
        ]
        
        # Set default selection
        self.mesh_name = suggested
        
        console_print("✓ All data stored in class variables")
        console_print("✓ NOW spawning popup...\n")
        
        return context.window_manager.invoke_props_dialog(self, width=400)
    
    def draw(self, context):
        layout = self.layout
        
        # Read class variables
        armature_name = BONEY_OT_show_mesh_selector._armature_name
        suggested_mesh = BONEY_OT_show_mesh_selector._suggested_mesh
        
        # Armature frame
        frame = layout.box()
        frame.label(text=f"Armature: {armature_name}", icon='ARMATURE_DATA')
        
        # Suggested frame
        frame = layout.box()
        frame.label(text=f"Suggested: {suggested_mesh}", icon='SOLO_ON')
        
        layout.separator()
        
        # Dropdown for mesh selection
        layout.prop(self, "mesh_name", text="Body mesh")
    
    def execute(self, context):
        """Called when OK is clicked"""
        global BODY_MESH_NAME, SELECTED_BODY_MESH
        SELECTED_BODY_MESH = self.mesh_name
        BODY_MESH_NAME = self.mesh_name
        
        console_print(f"\n{'='*80}")
        console_print(f"Selected body mesh: {self.mesh_name}")
        console_print(f"{'='*80}")
        
        run_crawler()
        return {'FINISHED'}


# ============================================================================
# EXECUTION
# ============================================================================

def register():
    """Register Blender operators."""
    bpy.utils.register_class(BONEY_OT_select_mesh)
    bpy.utils.register_class(BONEY_OT_show_mesh_selector)


def unregister():
    """Unregister Blender operators."""
    bpy.utils.unregister_class(BONEY_OT_select_mesh)
    bpy.utils.unregister_class(BONEY_OT_show_mesh_selector)


if __name__ == "__main__":
    # Register operators
    try:
        unregister()
    except:
        pass
    register()
    
    console_print("BONEY operators registered. Opening mesh selector...")
    
    # Show mesh selector popup
    result = bpy.ops.boney.show_mesh_selector('INVOKE_DEFAULT')
    
    if result == {'CANCELLED'}:
        console_print("Mesh selection cancelled or failed (check active object is armature)")


