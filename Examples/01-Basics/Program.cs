using System.Reflection;

// ============================================================
// Пример 1. Основы рефлексии: Type, Assembly, обход членов типа
// ============================================================

// --- 1. Два способа получить Type ---
// typeof — известен тип на этапе компиляции
Type t1 = typeof(Person);

// GetType() — объект уже существует
Person person = new Person { Name = "Анна", Age = 25 };
Type t2 = person.GetType();

// GetType("полное имя") — имя типа известно только строкой (например, из конфига)
Type? t3 = Type.GetType("Basics.Person, 01-Basics");

Console.WriteLine($"t1 == t2 == t3: {t1 == t2 && t2 == t3}");

// --- 2. Сборка и метаданные ---
Assembly assembly = typeof(Person).Assembly;
Console.WriteLine($"\nСборка: {assembly.GetName().Name}");
Console.WriteLine($"Полное имя типа: {t1.FullName}");
Console.WriteLine($"Базовый тип: {t1.BaseType?.Name}");
Console.WriteLine($"Реализованные интерфейсы: {string.Join(", ", t1.GetInterfaces().Select(i => i.Name))}");

// --- 3. Свойства, поля, методы, конструкторы ---
Console.WriteLine("\n--- Свойства ---");
foreach (PropertyInfo prop in t1.GetProperties())
    Console.WriteLine($"{prop.PropertyType.Name} {prop.Name} {{ {(prop.CanRead ? "get; " : "")}{(prop.CanWrite ? "set;" : "")} }}");

Console.WriteLine("\n--- Поля ---");
foreach (FieldInfo field in t1.GetFields(BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance))
    Console.WriteLine($"{field.FieldType.Name} {field.Name} (private: {!field.IsPublic})");

Console.WriteLine("\n--- Методы (только объявленные в классе) ---");
foreach (MethodInfo method in t1.GetMethods(BindingFlags.Public | BindingFlags.Instance | BindingFlags.DeclaredOnly))
    Console.WriteLine($"{method.ReturnType.Name} {method.Name}({string.Join(", ", method.GetParameters().Select(p => $"{p.ParameterType.Name} {p.Name}"))})");

Console.WriteLine("\n--- Конструкторы ---");
foreach (ConstructorInfo ctor in t1.GetConstructors())
    Console.WriteLine($"ctor({string.Join(", ", ctor.GetParameters().Select(p => $"{p.ParameterType.Name} {p.Name}"))})");

// --- 4. Рефлексия над generics ---
Type listType = typeof(List<Person>);
Console.WriteLine($"\nList<Person> — обобщённое определение? {listType.IsGenericType}");
Console.WriteLine($"Аргументы generic-параметров: {string.Join(", ", listType.GetGenericArguments().Select(a => a.Name))}");
Console.WriteLine($"Открытый тип: {typeof(List<>).IsGenericTypeDefinition}");

// --- 5. Тип анонимного объекта ---
var anon = new { Id = 1, Title = "тест" };
Console.WriteLine($"\nАнонимный тип: {anon.GetType().Name}");
foreach (PropertyInfo prop in anon.GetType().GetProperties())
    Console.WriteLine($"  {prop.Name} = {prop.GetValue(anon)}");

public class Person : IComparable<Person>
{
    private int _secretNumber = 42;
    public static int Count;

    public string Name { get; set; } = "";
    public int Age { get; set; }

    public Person() { }

    public Person(string name, int age)
    {
        Name = name;
        Age = age;
    }

    public string Describe() => $"{Name}, {Age} лет";

    public int CompareTo(Person? other) => Age.CompareTo(other?.Age);
}
