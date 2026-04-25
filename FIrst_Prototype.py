# Config: naming rules
BODY_KEYWORDS = {
    "head": ["head", "face"],
    "torso": ["torso","chest", "body"],
    "pelvis": ["pelvis", "hip", "hips"],
    "upper_arm": ["upper_arm", "arm_upper", "bicep"],
    "lower_arm": ["lower_arm", "forearm"],
    "hand": ["hand"],
    "upper_leg": ["upper_leg", "thigh"],
    "lower_leg": ["lower_leg", "shin"],
    "foot": ["foot"]
}

# HELPERS

def normalize_name(name: str):
    return name.lower().replace(" ", "_")

def match_body_part(layer_name: str):
    """
    Match the grease pencil layer to body part.
    """
n = normalize_name(layer_name)

for part, keywords in BODY_KEYWORDS.items():
    for k in keywords:
        if k in n:
            return part
return None


# MAIN ANALYSIS FUNCTION

def analyze_grease_pencil(obj):
    """
    Turn grease pencil into a structured body map
    """

    if obj is None:
        print("No object selected")
        return {}
    
    if obj.type != 'GPENCIL' and obj.type != 'GREASEPENCIL':
        print("Selected object is not Grease Pencil")
        return {}
    
    body_map = {}

    #Greace pencil data access
    gp = obj.data

    for layer in gp.layers:
        layer_name = layer.info
         
        part = match_body_part(layer_name)
        
        if part:
            #detects if left or right
            if ".l" in normalize_name(layer_name) or "left" in normalize_name(layer_name):
                key = f"{part}.L"
            elif ".r" in normalize_name(layer_name) or "right" in normalize_name(layer_name):
                key = f"{part}.R"
            else:
                key = part

            body_map[key] = layer

        else:
            print(f"Unmapped layer: {layer_name}")

    return body_map

#TEST RUN

obj = bpy.context.active_object
result = analyze_grease_pencil(obj)

print("\n--- BODY MAP RESULTS ---")
for k, v in result.items():
    print(k, "->", v.info)