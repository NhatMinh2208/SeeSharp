using System.Text.Json;
using SeeSharp.Blender;
namespace BlenderSync.Handlers;
public class CreatedHandler : IBlenderEventHandler {
    public string EventType => "created";

    public event Action<string>? OnCreated;

    public void Handle(JsonElement root) {
        OnCreated?.Invoke(root.GetProperty("id").GetString());
    }
}
