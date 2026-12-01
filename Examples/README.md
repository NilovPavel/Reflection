# Примеры кода к занятию «Рефлексия в C#»

Каждый пример — самостоятельный консольный проект (.NET 10).

## Запуск

```powershell
# Примеры 1–3 — одиночные проекты
dotnet run --project .\01-Basics
dotnet run --project .\02-Attributes
dotnet run --project .\03-Invocation

# Пример 4 — плагинная система (несколько сборок)
.\04-PluginSystem\build-and-run.ps1
```

## Содержание

| Пример | Тема | Что демонстрирует |
|---|---|---|
| `01-Basics` | Основы | `typeof`/`GetType`, `Assembly`, обход свойств/полей/методов/конструкторов, generic-типы |
| `02-Attributes` | Атрибуты | `[Obsolete]`, создание своих атрибутов, `GetCustomAttribute`, `AttributeUsage` |
| `03-Invocation` | Позднее связывание | `Activator.CreateInstance`, `MethodInfo.Invoke`, приватные поля, кэширование делегатов, замер производительности |
| `04-PluginSystem` | Практика | Загрузка сборок из папки, поиск реализаций `IPlugin`, простая плагинная система |
