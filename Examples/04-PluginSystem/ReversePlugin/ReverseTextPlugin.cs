using PluginContract;

namespace ReversePlugin;

/// <summary>Плагин разворачивает строку задом наперёд.</summary>
public class ReverseTextPlugin : IPlugin
{
    public string Name => "Реверс строки";

    public string Execute(string input) => new string(input.Reverse().ToArray());
}
