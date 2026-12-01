using System.Diagnostics;
using System.Reflection;

// ============================================================
// Пример 3. Позднее связывание: создание объектов и вызов членов
// ============================================================

// --- 1. Создание объектов без new: Activator.CreateInstance ---
Console.WriteLine("--- Activator.CreateInstance ---");

// Параметрless конструктор
object? obj = Activator.CreateInstance(typeof(Calculator));
Console.WriteLine($"Создан: {obj?.GetType().Name}");

// Конструктор с параметрами
object? obj2 = Activator.CreateInstance(typeof(Calculator), 100);
Console.WriteLine($"Создан с параметром: {obj2}");

// --- 2. Вызов методов через MethodInfo ---
Console.WriteLine("\n--- MethodInfo.Invoke ---");
MethodInfo? add = typeof(Calculator).GetMethod("Add");
object? result = add?.Invoke(obj, new object[] { 5, 7 });
Console.WriteLine($"Add(5, 7) = {result}");

// --- 3. Чтение/запись свойств и приватных полей ---
Console.WriteLine("\n--- Свойства и приватные поля ---");
PropertyInfo? memoryProp = typeof(Calculator).GetProperty("Memory");
memoryProp?.SetValue(obj, 999);
Console.WriteLine($"Memory после SetValue: {memoryProp?.GetValue(obj)}");

// Приватные члены доступны через BindingFlags
FieldInfo? secret = typeof(Calculator).GetField("_manufacturer", BindingFlags.NonPublic | BindingFlags.Instance);
Console.WriteLine($"Приватное поле _manufacturer = {secret?.GetValue(obj)}");

// --- 4. Ускорение: отражение -> делегат (кэширование) ---
Console.WriteLine("\n--- Производительность: Invoke vs делегат ---");

MethodInfo mul = typeof(Calculator).GetMethod("Multiply")!;
Func<int, int, int> mulDelegate = (Func<int, int, int>)Delegate.CreateDelegate(
    typeof(Func<int, int, int>), null, mul);

const int iterations = 1_000_000;

var sw = Stopwatch.StartNew();
for (int i = 0; i < iterations; i++)
    mul.Invoke(null, new object[] { i, 2 });
sw.Stop();
Console.WriteLine($"MethodInfo.Invoke:     {sw.ElapsedMilliseconds} мс");

sw.Restart();
for (int i = 0; i < iterations; i++)
    mulDelegate(i, 2);
sw.Stop();
Console.WriteLine($"Delegate (кэшированный): {sw.ElapsedMilliseconds} мс");

// --- 5. Рефлексия по строке: "метод по имени из конфига" ---
Console.WriteLine("\n--- Вызов по имени (сценарий конфигурации) ---");
string methodNameFromConfig = "Divide"; // представим, что прочитано из appsettings.json
MethodInfo? method = typeof(Calculator).GetMethod(methodNameFromConfig);
object? divResult = method?.Invoke(null, new object[] { 20, 4 });
Console.WriteLine($"{methodNameFromConfig}(20, 4) = {divResult}");

#pragma warning disable CS0414 // поле используется только через рефлексию
public class Calculator
{
    private readonly string _manufacturer = "Otus";

    public int Memory { get; set; }

    public Calculator() { }

    public Calculator(int initial)
    {
        Memory = initial;
        Console.WriteLine($"  (ctor с параметром initial={initial})");
    }

    public int Add(int a, int b) => a + b;

    public static int Multiply(int a, int b) => a * b;

    public static double Divide(double a, double b) => a / b;
}
