using System.Text.Json;
using SeeSharp.Blender;
namespace BlenderSync.Handlers;
public class SelectedHandler : IBlenderEventHandler {
    public string EventType => "selected";
    public event Action<string>? OnSelected;

    public void Handle(JsonElement root) {
        OnSelected?.Invoke(root.GetProperty("id").GetString());
    }
}