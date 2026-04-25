bl_info = {
    "name": "2.5D Auto-Rig",
    "author": "Igor, Eesha, Jackie",
    "version": (0,0,1),
    "blender": (5,1,1),
    "location": "View3D > Sidebar > GP Rig",
    "description": "Prototype for grease pencil rigging",
    "category": "Animation",
}

import bpy

# OPERATOR

class GP_RIG_OT_test_operator(bpy.types.Operator):
    bl_idname = "gp_rig.test_operator"
    bl_label = "Test Button"
    bl_description = "Test if the addon works"

        def execute(self, context):
            print("Button pressed!")

            return {'FINISHED'}
    
# PANEL (UI)

class GP_RIG_PT_main)panel(bpy.types.Panel):
    bl_label = "GP Auto Rig"
    bl_idname = "GP_RIG_PT_main_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "GP Rig"

    def draw(self, context):
        layout = self.layout

        # Button that calls on operator
        layout.operator("gp_rig.test_operator")

#REGISTRATION

classes = (
    GP_RIG_OT_test_operator,
    GP_RIG_PT_main_panel,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    
def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    register()

