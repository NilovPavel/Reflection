using System.Reflection;

// ============================================================
// Пример 2. Атрибуты: стандартные и пользовательские
// ============================================================

// --- 1. Стандартный атрибут [Obsolete] ---
ReportPrinter printer = new ReportPrinter();
printer.PrintOld(); // компилятор выдаст warning, но код выполнится

// --- 2. Чтение атрибутов через рефлексию ---
Type type = typeof(ReportPrinter);

Console.WriteLine("--- Атрибуты класса ---");
foreach (CustomAttributeData data in type.GetCustomAttributesData())
    Console.WriteLine($"  {data.AttributeType.Name}: ({string.Join(", ", data.ConstructorArguments.Select(a => a.Value))})");

// Удобный типизированный доступ к одному атрибуту
DescriptionAttribute? classAttr = type.GetCustomAttribute<DescriptionAttribute>();
Console.WriteLine($"\nОписание класса: {classAttr?.Text}");

Console.WriteLine("\n--- Атрибуты методов ---");
foreach (MethodInfo method in type.GetMethods(BindingFlags.Public | BindingFlags.Instance | BindingFlags.DeclaredOnly))
{
    DescriptionAttribute? attr = method.GetCustomAttribute<DescriptionAttribute>();
    if (attr is not null)
        Console.WriteLine($"  {method.Name}: {attr.Text}");
}

// --- 3. Атрибут с именованными параметрами и ограничениями ---
HelpTopicAttribute? help = typeof(PaymentService).GetCustomAttribute<HelpTopicAttribute>();
Console.WriteLine($"\nHelpTopic: {help?.Topic}, приоритет={help?.Priority}");

// --- 4. Атрибут, читаемый из отражённой сборки (не загружая её!) ---
// CustomAttributeData позволяет читать метаданные без выполнения кода сборки.
Assembly asm = typeof(Program).Assembly;
AssemblyInformationalVersionAttribute? version = asm.GetCustomAttribute<AssemblyInformationalVersionAttribute>();
Console.WriteLine($"\nВерсия сборки (InformationalVersion): {version?.InformationalVersion}");

// ==================== Определения атрибутов ====================

/// <summary>Простой атрибут-описание. Можно вешать на класс или метод.</summary>
[AttributeUsage(AttributeTargets.Class | AttributeTargets.Method, AllowMultiple = false)]
public class DescriptionAttribute : Attribute
{
    public string Text { get; }
    public DescriptionAttribute(string text) => Text = text;
}

/// <summary>Атрибут с именованным параметром (priority передаётся по имени).</summary>
[AttributeUsage(AttributeTargets.Class)]
public class HelpTopicAttribute : Attribute
{
    public string Topic { get; }          // позиционный параметр (через конструктор)
    public int Priority { get; set; }     // именованный параметр

    public HelpTopicAttribute(string topic) => Topic = topic;
}

// ==================== Классы-мишени ====================

[Description("Печатает отчёты в разных форматах")]
public class ReportPrinter
{
    [Description("Печать отчёта (устаревший формат)")]
    [Obsolete("Используйте Print. Этот метод будет удалён в версии 3.0")]
    public void PrintOld() => Console.WriteLine("Печать (старый формат)...");

    [Description("Печать отчёта актуальным форматом")]
    public void Print() => Console.WriteLine("Печать отчёта...");
}

[HelpTopic("Оплата", Priority = 10)]
public class PaymentService { }
