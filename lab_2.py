from googletrans import Translator, LANGUAGES

translator = Translator()

def TransLate(text, lang):
    try:
        trans = translator.translate(text, dest=lang)
        return trans.text
    
    except Exception as e:
        return f"Помилка перекладу: {e}"

def LangDetect(txt):
    try:
        detect = translator.detect(txt)

        return f"Detected(lang={detect.lang}, confidence={detect.confidence})"
    
    except Exception as e:
        return f"Помилка визначення мови: {e}"

def CodeLang(lang):

    lang = lang.lower().strip()
    
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
            
    return "Мову не знайдено"



if __name__ == "__main__":
    txt = "Доброго дня. Як справи?"
    target_lang = "en"

    print(f"Tекст: {txt}")
    print(f"Мова: {LangDetect(txt)}")
    print(TransLate(txt, target_lang))
    print(f"'En'= {CodeLang('En')}")
    print(f"Назва для 'english': {CodeLang('English')}")

    
    user_text = input("Введіть текст: ")
    user_lang = input("Введіть код мови: ")
    
    result = TransLate(user_text, user_lang)
    print(f"Результат: {result}")