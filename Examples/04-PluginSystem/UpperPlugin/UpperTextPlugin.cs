using PluginContract;

namespace UpperPlugin;

/// <summary>Плагин переводит текст в ВЕРХНИЙ РЕГИСТР.</summary>
public class UpperTextPlugin : IPlugin
{
    public string Name => "Верхний регистр";

    public string Execute(string input) => input.ToUpperInvariant();
}
