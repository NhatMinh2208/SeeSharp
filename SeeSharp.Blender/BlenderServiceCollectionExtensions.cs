using System.Reflection;
using Microsoft.Extensions.DependencyInjection;

namespace SeeSharp.Blender;

public static class BlenderServiceCollectionExtensions
{
    public static IServiceCollection AddBlenderSync(
        this IServiceCollection services,
        Assembly assembly) 
    {
        // Register shared and project-specific handlers.
        AddHandlers(services, assembly);

        // Register communication services.
        services.AddSingleton<BlenderCommandSender>();
        services.AddSingleton<BlenderEventDispatcher>();
        services.AddSingleton<BlenderEventListener>();

        return services;
    }
    public static IServiceCollection AddHandlers(
        this IServiceCollection services,
        Assembly assembly)
    {
        // Register shared handlers
        RegisterHandlers(services, typeof(BlenderEventDispatcher).Assembly);

        // Register project-specific handlers
        RegisterHandlers(services, assembly);
        return services;
    }

    private static void RegisterHandlers(
        IServiceCollection services,
        Assembly assembly)
    {
        var handlerTypes = assembly.GetTypes()
            .Where(type =>
                type.IsClass &&
                !type.IsAbstract &&
                type.Namespace?.Contains(".Handlers") == true);

        foreach (var type in handlerTypes)
        {
            if (typeof(IBlenderEventHandler).IsAssignableFrom(type))
            {
                services.AddSingleton(type);
                services.AddSingleton(
                    typeof(IBlenderEventHandler),
                    sp => sp.GetRequiredService(type));
            }
            else if (typeof(IBlenderArchiveEventHandler).IsAssignableFrom(type))
            {
                services.AddSingleton(type);
                services.AddSingleton(
                    typeof(IBlenderArchiveEventHandler),
                    sp => sp.GetRequiredService(type));
            }
        }
    }
}