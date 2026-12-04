import bpy
from ...transport.receiver import start, stop
from ...core.receiver import Receiver
from .dispatcher import dispatcher

class CommandListenerProps(bpy.types.PropertyGroup):
    enabled: bpy.props.BoolProperty(
        name="Enable Listener",
        description="Listen for commands sent from Blazor",
        default=False,
        update=lambda self, context: toggle_receiver(self, context)
    )

receiver = Receiver(dispatcher)

def toggle_receiver(self, context):
    if self.enabled:
        print(receiver.dispatcher._handlers)
        start(receiver)
    else:
        stop()

class CommandListenerPanel(bpy.types.Panel):
    bl_label = "Listener"
    bl_idname = "VIEW3D_PT_listener"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "SeeSharp"

    def draw(self, context):
        layout = self.layout
        props = context.scene.listener_props
        layout.prop(props, "enabled")

classes = (
    CommandListenerProps,
    CommandListenerPanel
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Scene.listener_props = bpy.props.PointerProperty(
        type=CommandListenerProps
    )
    print("[BlazorReceiver] Add-on registered")


def unregister():
    stop()
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

    del bpy.types.Scene.listener_props
    print("[BlazorReceiver] Add-on unregistered")