namespace PluginContract;

/// <summary>
/// Контракт плагина. Хост-приложение знает только этот интерфейс,
/// а конкретные реализации обнаруживаются через рефлексию.
/// </summary>
public interface IPlugin
{
    string Name { get; }
    string Execute(string input);
}
