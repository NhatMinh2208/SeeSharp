import bpy
import json
class EdgeProps(bpy.types.PropertyGroup):
    json_data: bpy.props.StringProperty(name="Edge JSON Data")

def draw_dict(layout, data, level=0):
    """Recursively draw any dict or list in Blender UI."""
    if isinstance(data, dict):
        for key, value in data.items():
            row = layout.row()
            if isinstance(value, (dict, list)):
                col = layout.column()
                col.label(text=f"{key}:")
                box = col.box()
                draw_dict(box, value, level + 1)
            else:
                row.label(text=f"{key}: {value}")
    elif isinstance(data, list):
        for i, entry in enumerate(data):
            col = layout.column()
            col.label(text=f"[{i}]")
            if isinstance(entry, (dict, list)):
                box = col.box()
                draw_dict(box, entry, level + 1)
            else:
                col.label(text=str(entry))
class EdgePanel(bpy.types.Panel):
    bl_label = "Edge Settings"
    bl_idname = "EDGE_DATA_PT_panel"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_context = "data"   # → this puts the panel under Object Data Properties

    @classmethod
    def poll(cls, context):
        obj = context.object
        return obj and obj.get("is_edge") == True
    
    def draw(self, context):
        layout = self.layout
        obj = context.object

        json_str = obj.edge_data.json_data
        if not json_str:
            layout.label(text="No data.")
            return

        try:
            data = json.loads(json_str)
            draw_dict(layout.box(), data)
        except Exception as e:
            layout.label(text=f"JSON Error: {e}")

classes = (
    EdgeProps,
    EdgePanel
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Object.edge_data = bpy.props.PointerProperty(type=EdgeProps)

def unregister():
    del bpy.types.Object.edge_data

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)