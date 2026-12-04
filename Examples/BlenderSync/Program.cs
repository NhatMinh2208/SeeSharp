using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Web;
using SeeSharp.Blender;

ProgressBar.Silent = true;

var builder = WebApplication.CreateBuilder(args);
builder.Services.AddRazorPages();
builder.Services.AddServerSideBlazor();

builder.Services.AddBlenderSync(typeof(Program).Assembly);

var app = builder.Build();

var eventListener = app.Services.GetRequiredService<BlenderEventListener>();
_ = eventListener.StartAsync();

if (!app.Environment.IsDevelopment())
{
    // The default HSTS value is 30 days. You may want to change this for production scenarios, see https://aka.ms/aspnetcore-hsts.
    app.UseHsts();
}

app.UseHttpsRedirection();

app.UseStaticFiles();

app.UseRouting();

app.MapBlazorHub();
app.MapFallbackToPage("/_Host");

app.Run();