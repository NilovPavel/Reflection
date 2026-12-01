# -*- coding: utf-8 -*-
"""Генерация презентации PowerPoint к занятию «Рефлексия в C#»."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

ACCENT = RGBColor(0x1F, 0x6F, 0xC4)
DARK = RGBColor(0x20, 0x2A, 0x35)
GRAY = RGBColor(0x5A, 0x64, 0x70)
CODE_BG = RGBColor(0x1C, 0x23, 0x33)
CODE_FG = RGBColor(0xE6, 0xED, 0xF3)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def add_slide():
    return prs.slides.add_slide(BLANK)


def set_bg(slide, color):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color


def add_title(slide, text, color=DARK, top=0.4):
    box = slide.shapes.add_textbox(Inches(0.6), Inches(top), Inches(12.1), Inches(0.9))
    tf = box.text_frame
    tf.text = text
    p = tf.paragraphs[0]
    p.font.size = Pt(34)
    p.font.bold = True
    p.font.color.rgb = color
    return box


def add_bullets(slide, items, top=1.5, left=0.7, width=12.0, height=5.4, size=20):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    first = True
    for item in items:
        if isinstance(item, tuple):
            text, level = item
        else:
            text, level = item, 0
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.text = text
        p.level = level
        p.font.size = Pt(size if level == 0 else size - 3)
        p.font.color.rgb = DARK if level == 0 else GRAY
        p.space_after = Pt(8)
    return box


def add_code(slide, code, top=1.4, height=5.5, size=14):
    box = slide.shapes.add_textbox(Inches(0.6), Inches(top), Inches(12.1), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = CODE_BG
    box.line.color.rgb = RGBColor(0x30, 0x36, 0x3D)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.25)
    tf.margin_top = Inches(0.15)
    lines = code.strip("\n").split("\n")
    first = True
    for line in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.text = line
        p.font.size = Pt(size)
        p.font.name = "Consolas"
        p.font.color.rgb = CODE_FG
        p.space_after = Pt(2)


_footer_count = 0


def add_footer(slide, num=None):
    global _footer_count
    _footer_count += 1
    box = slide.shapes.add_textbox(Inches(12.4), Inches(7.05), Inches(0.8), Inches(0.35))
    p = box.text_frame.paragraphs[0]
    p.text = str(_footer_count)
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY
    p.alignment = PP_ALIGN.RIGHT


def bullets_slide(title, items, num, size=20):
    s = add_slide()
    add_title(s, title)
    add_bullets(s, items, size=size)
    add_footer(s, num)
    return s


def code_slide(title, code, num=None, size=14, note=None):
    s = add_slide()
    add_title(s, title)
    add_code(s, code, size=size)
    if note:
        box = s.shapes.add_textbox(Inches(0.6), Inches(6.8), Inches(12.1), Inches(0.5))
        p = box.text_frame.paragraphs[0]
        p.text = note
        p.font.size = Pt(13)
        p.font.color.rgb = GRAY
    add_footer(s, num)
    return s


# ── 1. Титул ──────────────────────────────────────────────
s = add_slide()
set_bg(s, DARK)
box = s.shapes.add_textbox(Inches(1), Inches(2.6), Inches(11.3), Inches(1.4))
p = box.text_frame.paragraphs[0]
p.text = "Рефлексия в C#"
p.font.size = Pt(54)
p.font.bold = True
p.font.color.rgb = WHITE
box2 = s.shapes.add_textbox(Inches(1), Inches(4.0), Inches(11.3), Inches(1.6))
tf = box2.text_frame
tf.text = "Исследование и изменение программы во время её выполнения"
tf.paragraphs[0].font.size = Pt(24)
tf.paragraphs[0].font.color.rgb = RGBColor(0xAD, 0xB8, 0xC4)
p2 = tf.add_paragraph()
p2.text = "Продвинский курс · Занятие · C# / .NET"
p2.font.size = Pt(18)
p2.font.color.rgb = GRAY

# ── 2. План ───────────────────────────────────────────────
bullets_slide("План занятия", [
    "Что такое рефлексия и метаданные",
    "Тип System.Type: получение и обход членов",
    "Атрибуты: стандартные и собственные",
    "Позднее связывание: создание объектов, вызов методов",
    "Реальные применения: плагины, сериализаторы, DI",
    "Производительность и подводные камни",
    "Итоги и домашнее задание",
], 2)

# ── 3. Что такое рефлексия ────────────────────────────────
bullets_slide("Что такое рефлексия?", [
    "Механизм, позволяющий программе исследовать собственную структуру во время выполнения:",
    ("типы, их члены, атрибуты — и динамически вызывать код", 1),
    "Работает благодаря метаданным, которые компилятор кладёт в сборку",
    "Решения принимаются во время выполнения, а не компиляции",
    "Пространство имён: System.Reflection",
    "Аналоги: Java Reflection, Python introspection",
], 3)

# ── 4. Метаданные ─────────────────────────────────────────
s = add_slide()
add_title(s, "Метаданные: где живёт информация")
add_bullets(s, [
    "Сборка (.dll / .exe) = IL-код + таблицы метаданных + манифест",
    "TypeDef — описание каждого типа",
    "MethodDef / FieldDef / PropertyDef — методы, поля, свойства",
    "CustomAttribute — висящие атрибуты",
    "MemberRef, AssemblyRef — ссылки на внешние члены и сборки",
    "Рефлексия — чтение этих таблиц через удобный API",
    ("ildasm, ILSpy, dnSpy — посмотреть метаданные глазами", 1),
], 4)

# ── 5. Точки входа ────────────────────────────────────────
code_slide("Точки входа: как получить Type", """
using System.Reflection;

// 1. Известен тип на этапе компиляции
Type t1 = typeof(Person);

// 2. Есть готовый объект
Person p = new Person();
Type t2 = p.GetType();

// 3. Имя типа приходит строкой (из конфига, сети…)
Type? t3 = Type.GetType("MyApp.Person, MyAssembly");

// 4. Из загруженной сборки
Assembly asm = typeof(Program).Assembly;
Type? t4 = asm.GetType("MyApp.Person");
""", 5)

# ── 6. Обход членов ───────────────────────────────────────
code_slide("Обход членов типа", """
Type t = typeof(Person);

foreach (var prop in t.GetProperties())
    Console.WriteLine($"{prop.PropertyType.Name} {prop.Name}");

foreach (var m in t.GetMethods())
    Console.WriteLine(m.Name);

foreach (var c in t.GetConstructors())
    Console.WriteLine(c);

// GetProperties / GetFields / GetMethods / GetConstructors
// GetEvents / GetInterfaces
""", 6, note="По умолчанию — только публичные члены; методы object доступны без DeclaredOnly")

# ── 6a. Иерархия типов рефлексии ─────────────────────────
code_slide("Иерархия типов рефлексии", """
System.Object
└── MemberInfo                    // общая база всех членов типа
    ├── FieldInfo                 // поля
    ├── MethodBase                // база для вызываемых
    │   ├── MethodInfo            // методы (+ ReturnType)
    │   └── ConstructorInfo       // конструкторы
    ├── PropertyInfo              // свойства (get/set-аксессоры)
    ├── EventInfo                 // события
    └── Type → TypeInfo           // сам тип — тоже член!

Assembly, Module, ParameterInfo   // отдельные ветки от Object
""", size=17, note="MemberInfo даёт Name, DeclaringType, GetCustomAttributes() · всё, что несёт атрибуты, реализует ICustomAttributeProvider")

# ── 7. BindingFlags ───────────────────────────────────────
code_slide("BindingFlags: добраться до приватного", """
const BindingFlags flags =
      BindingFlags.Instance | BindingFlags.NonPublic
    | BindingFlags.Public;

var field = t.GetField("_secretNumber", flags);
Console.WriteLine(field.GetValue(person));  // 42

var privateCtor = t.GetConstructor(
    BindingFlags.Instance | BindingFlags.NonPublic,
    null, Type.EmptyTypes, null);
""", 7, note="⚠ Рефлексия обходит инкапсуляцию — инструмент для фреймворков, тестов и отладки")

# ── 8. Демо 1 ─────────────────────────────────────────────
bullets_slide("Демо №1 — Basics (Examples/01-Basics)", [
    "Четыре способа получить Type",
    "Обход свойств, полей (включая приватные), методов, конструкторов",
    "Рефлексия над generic-типами: typeof(List<>), GetGenericArguments()",
    "Анонимные типы тоже отражаются",
    "Запуск: dotnet run --project .\\01-Basics",
], 8)

# ── 9. Атрибуты ───────────────────────────────────────────
code_slide("Атрибуты: метаданные поверх метаданных", """
[Obsolete("Используйте Print()")]
public void PrintOld() { }

[Description("Печать отчёта")]
public void Print() { }

// Цель: класс, метод, свойство, параметр, сборка…
// Фреймворки читают свои атрибуты:
//   [Test], [Route], [HttpGet], [JsonPropertyName]
""", 9)

# ── 10. Свой атрибут ──────────────────────────────────────
code_slide("Свой атрибут", """
[AttributeUsage(AttributeTargets.Class | AttributeTargets.Method)]
public class DescriptionAttribute : Attribute
{
    public string Text { get; }
    public DescriptionAttribute(string text) => Text = text;
}

// Чтение:
var attr = type.GetCustomAttribute<DescriptionAttribute>();
var all  = type.GetCustomAttributesData(); // без выполнения кода сборки
""", 10, note="Соглашение: суффикс Attribute в имени, в коде пишем без него")

# ── 11. Демо 2 ────────────────────────────────────────────
bullets_slide("Демо №2 — Attributes (Examples/02-Attributes)", [
    "Стандартный [Obsolete]: warning компилятора",
    "Свой DescriptionAttribute на классах и методах",
    "Именованные параметры: [HelpTopic(\"Оплата\", Priority = 10)]",
    "AttributeUsage: ограничение целей, AllowMultiple",
    "Запуск: dotnet run --project .\\02-Attributes",
], 11)

# ── 12. Activator ─────────────────────────────────────────
code_slide("Позднее связывание: создаём объекты", """
// Без new — по Type
object? obj = Activator.CreateInstance(typeof(Calculator));

// Конструктор с параметрами
object? obj2 = Activator.CreateInstance(typeof(Calculator), 100);

// Создать List<T> по любому T
object list = Activator.CreateInstance(
    typeof(List<>).MakeGenericType(t));
""", 12)

# ── 13. Invoke ────────────────────────────────────────────
code_slide("Вызываем методы и читаем свойства", """
var add = typeof(Calculator).GetMethod("Add");
object? result = add.Invoke(obj, new object[] { 5, 7 });

var prop = typeof(Calculator).GetProperty("Memory");
prop.SetValue(obj, 999);
object? v = prop.GetValue(obj);

// Статический метод — вместо экземпляра передаём null
var mul = typeof(Calculator).GetMethod("Multiply");
mul.Invoke(null, new object[] { 3, 4 });
""", 13, note="Имя метода может прийти из конфигурации — программа «не знает» о нём при компиляции")

# ── 14. Демо 3 ────────────────────────────────────────────
bullets_slide("Демо №3 — Invocation (Examples/03-Invocation)", [
    "Activator.CreateInstance — два конструктора",
    "MethodInfo.Invoke — статические и экземплярные методы",
    "Доступ к приватному полю через BindingFlags.NonPublic",
    "Замер: Invoke vs кэшированный делегат",
    "Запуск: dotnet run --project .\\03-Invocation",
], 14)

# ── 15. Применения ────────────────────────────────────────
s = add_slide()
add_title(s, "Где рефлексия работает на вас каждый день")
rows = [
    ("Технология", "Как использует рефлексию"),
    ("System.Text.Json / Newtonsoft.Json", "свойства, конструкторы, атрибуты сериализации"),
    ("ASP.NET Core MVC", "[Route], [HttpGet], model binding по именам"),
    ("xUnit / NUnit / MSTest", "ищет методы с [Test], строит тесты"),
    ("Entity Framework Core", "маппит классы на таблицы"),
    ("DI-контейнеры", "находят конструкторы, разрешают зависимости"),
]
table = s.shapes.add_table(len(rows), 2, Inches(0.6), Inches(1.6), Inches(12.1), Inches(4.6)).table
table.columns[0].width = Inches(4.6)
table.columns[1].width = Inches(7.5)
for r, (c1, c2) in enumerate(rows):
    for c, text in enumerate((c1, c2)):
        cell = table.cell(r, c)
        cell.text = text
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(16 if r else 18)
            if r == 0:
                p.font.bold = True
                p.font.color.rgb = ACCENT
add_footer(s, 15)

# ── 16. Демо 4 ────────────────────────────────────────────
code_slide("Демо №4 — плагинная система (Examples/04-PluginSystem)", """
foreach (var dll in Directory.GetFiles("plugins", "*.dll"))
{
    var asm = Assembly.LoadFrom(dll);
    foreach (var type in asm.GetTypes())
        if (typeof(IPlugin).IsAssignableFrom(type) && !type.IsAbstract)
            plugins.Add((IPlugin)Activator.CreateInstance(type));
}
""", 16, note="Хост не знает о плагинах при компиляции · контракт IPlugin в отдельной сборке · запуск: .\\04-PluginSystem\\build-and-run.ps1")

# ── 17. Производительность ────────────────────────────────
bullets_slide("Производительность", [
    "Рефлексия медленнее прямых вызовов на порядки",
    "Кэшируйте Type, MethodInfo — получение из таблиц дорогое",
    "Однократно создавайте делегат: Delegate.CreateDelegate",
    "Горячие пути — Expression Trees или скомпилированные лямбды",
    ".NET 7+: Source Generators — System.Text.Json генерирует сериализатор на этапе компиляции",
    ("современный тренд: Reflection → Source Generators (AOT-friendly)", 1),
], 17)

# ── 18. Подводные камни ───────────────────────────────────
bullets_slide("Подводные камни", [
    "Переименование членов ломает «магию» строк — используйте nameof",
    "Invoke оборачивает ошибки в TargetInvocationException — смотрите InnerException",
    "Удаление / обфускация кода ломает сериализаторы и ORM",
    "AOT и тримминг вырезают метаданные → рефлексия может падать",
    "Обход приватности — хрупкие контракты",
], 18)

# ── 19. Итоги ─────────────────────────────────────────────
bullets_slide("Итоги", [
    "Метаданные в сборке → API в System.Reflection",
    "typeof / GetType() → Type → члены → атрибуты → вызовы",
    "Атрибуты = расширяемые декларативные метаданные",
    "Рефлексия питает сериализаторы, ORM, тесты, DI, плагины",
    "Кэшируйте и заменяйте на делегаты / генераторы в горячем коде",
], 19)

# ── 20. ДЗ ────────────────────────────────────────────────
bullets_slide("Домашнее задание", [
    "База: «мини-сериализатор» — обойти свойства объекта через рефлексию, вывести Name = Value",
    "Средне: атрибут [Hide] исключает свойство из вывода",
    "Продвинуто: атрибут [PluginOrder(1)] задаёт порядок выполнения плагинов",
    "Все приёмы разобраны в Examples/",
], 20)

prs.save("Reflection-Lesson.pptx")
print("saved Reflection-Lesson.pptx,", len(prs.slides.__iter__.__self__._sldIdLst), "slides")
