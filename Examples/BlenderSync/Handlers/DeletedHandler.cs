using System.Text.Json;
using SeeSharp.Blender;
namespace BlenderSync.Handlers;
public class DeletedHandler : IBlenderEventHandler {
    public string EventType => "deleted";
    public event Action<string>? OnDeleted;

    public void Handle(JsonElement root) {
        OnDeleted?.Invoke(root.GetProperty("id").GetString());
    }
}