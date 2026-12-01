using System.Reflection;
using PluginContract;

// ============================================================
// Пример 4. Реальное применение: плагинная система
// Хост-приложение загружает DLL из папки plugins и находит
// реализации IPlugin, о которых оно ничего не знало на этапе
// компиляции.
// ============================================================

List<IPlugin> plugins = PluginLoader.LoadFrom("plugins");

if (plugins.Count == 0)
{
    Console.WriteLine("Плагины не найдены. Сначала выполните build-and-run.ps1");
    return;
}

Console.WriteLine($"Загружено плагинов: {plugins.Count}\n");

string text = "Привет, рефлексия!";

foreach (IPlugin plugin in plugins)
{
    Console.WriteLine($"[{plugin.Name}]");
    Console.WriteLine($"  Вход:  {text}");
    Console.WriteLine($"  Выход: {plugin.Execute(text)}\n");
}

// ==================== Загрузчик плагинов ====================

public static class PluginLoader
{
    /// <summary>
    /// Загружает все *.dll из папки, ищет типы, реализующие IPlugin,
    /// и создаёт их экземпляры.
    /// </summary>
    public static List<IPlugin> LoadFrom(string folder)
    {
        var plugins = new List<IPlugin>();

        if (!Directory.Exists(folder))
            return plugins;

        foreach (string dllPath in Directory.GetFiles(folder, "*.dll"))
        {
            Assembly assembly;

            try
            {
                assembly = Assembly.LoadFrom(dllPath);
            }
            catch (BadImageFormatException)
            {
                continue; // пропускаем неродные DLL
            }

            // GetTypes + IsAssignableFrom: классический приём поиска реализаций
            foreach (Type type in assembly.GetTypes())
            {
                if (type.IsInterface || type.IsAbstract)
                    continue;

                if (typeof(IPlugin).IsAssignableFrom(type))
                {
                    if (Activator.CreateInstance(type) is IPlugin plugin)
                        plugins.Add(plugin);
                }
            }
        }

        return plugins;
    }
}
