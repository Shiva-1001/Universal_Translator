# gui/interface.py
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from src.translation import translate_text
from src.speech import speak_text

# Language dictionary
LANGUAGES = {
    'af': 'Afrikaans',
    'am': 'Amharic',
    'ar': 'Arabic',
    'as': 'Assamese',
    'av': 'Avar',
    'ay': 'Aymara',
    'az': 'Azerbaijani',
    'ba': 'Bashkir',
    'be': 'Belarusian',
    'bg': 'Bulgarian',
    'bh': 'Bihari',
    'bi': 'Bislama',
    'bn': 'Bengali',
    'bo': 'Tibetan',
    'br': 'Breton',
    'bs': 'Bosnian',
    'ca': 'Catalan',
    'ce': 'Chechen',
    'ch': 'Chamorro',
    'co': 'Corsican',
    'cs': 'Czech',
    'cu': 'Church Slavic',
    'cv': 'Chuvash',
    'cy': 'Welsh',
    'da': 'Danish',
    'de': 'German',
    'dv': 'Divehi',
    'dz': 'Dzongkha',
    'el': 'Greek',
    'en': 'English',
    'eo': 'Esperanto',
    'es': 'Spanish',
    'et': 'Estonian',
    'eu': 'Basque',
    'fa': 'Persian',
    'ff': 'Fulah',
    'fi': 'Finnish',
    'fj': 'Fijian',
    'fo': 'Faroese',
    'fr': 'French',
    'fy': 'Frisian',
    'ga': 'Irish',
    'gd': 'Scottish Gaelic',
    'gl': 'Galician',
    'gn': 'Guarani',
    'gu': 'Gujarati',
    'gv': 'Manx',
    'ha': 'Hausa',
    'he': 'Hebrew',
    'hi': 'Hindi',
    'ho': 'Hiri Motu',
    'hr': 'Croatian',
    'ht': 'Haitian Creole',
    'hu': 'Hungarian',
    'hy': 'Armenian',
    'hz': 'Herero',
    'id': 'Indonesian',
    'ig': 'Igbo',
    'ii': 'Sichuan Yi',
    'ik': 'Inupiaq',
    'io': 'Ido',
    'is': 'Icelandic',
    'it': 'Italian',
    'iu': 'Inuktitut',
    'ja': 'Japanese',
    'jv': 'Javanese',
    'ka': 'Georgian',
    'kg': 'Kongo',
    'ki': 'Kikuyu',
    'kj': 'Kuanyama',
    'kk': 'Kazakh',
    'kl': 'Kalaallisut',
    'km': 'Khmer',
    'kn': 'Kannada',
    'ko': 'Korean',
    'kr': 'Kanuri',
    'ks': 'Kashmiri',
    'ku': 'Kurdish',
    'kv': 'Komi',
    'kw': 'Cornish',
    'ky': 'Kyrgyz',
    'la': 'Latin',
    'lb': 'Luxembourgish',
    'lg': 'Ganda',
    'li': 'Limburgish',
    'ln': 'Lingala',
    'lo': 'Lao',
    'lt': 'Lithuanian',
    'lu': 'Luba-Katanga',
    'lv': 'Latvian',
    'mg': 'Malagasy',
    'mh': 'Marshallese',
    'mi': 'Maori',
    'mk': 'Macedonian',
    'ml': 'Malayalam',
    'mn': 'Mongolian',
    'mo': 'Moldavian',
    'mr': 'Marathi',
    'ms': 'Malay',
    'mt': 'Maltese',
    'my': 'Burmese',
    'na': 'Nauru',
    'nb': 'Norwegian Bokmål',
    'nd': 'North Ndebele',
    'ne': 'Nepali',
    'ng': 'Ndonga',
    'nl': 'Dutch',
    'nn': 'Norwegian Nynorsk',
    'no': 'Norwegian',
    'nr': 'South Ndebele',
    'nv': 'Navajo',
    'ny': 'Nyanja',
    'oc': 'Occitan',
    'oj': 'Ojibwe',
    'om': 'Oromo',
    'or': 'Odia',
    'os': 'Ossetic',
    'pa': 'Punjabi',
    'pi': 'Pali',
    'pl': 'Polish',
    'pm': 'Saint Pierre and Miquelon',
    'pn': 'Pitcairn',
    'pt': 'Portuguese',
    'qu': 'Quechua',
    'rm': 'Romansh',
    'rn': 'Kirundi',
    'ro': 'Romanian',
    'ru': 'Russian',
    'rw': 'Kinyarwanda',
    'sa': 'Sanskrit',
    'sc': 'Sardinian',
    'sd': 'Sindhi',
    'se': 'Northern Sámi',
    'sg': 'Sango',
    'si': 'Sinhala',
    'sk': 'Slovak',
    'sl': 'Slovenian',
    'sm': 'Samoan',
    'sn': 'Shona',
    'so': 'Somali',
    'sq': 'Albanian',
    'sr': 'Serbian',
    'ss': 'Swati',
    'st': 'Sotho',
    'su': 'Sundanese',
    'sv': 'Swedish',
    'sw': 'Swahili',
    'ta': 'Tamil',
    'te': 'Telugu',
    'tg': 'Tajik',
    'th': 'Thai',
    'ti': 'Tigrinya',
    'tk': 'Turkmen',
    'tl': 'Tagalog',
    'tn': 'Tswana',
    'to': 'Tongan',
    'tr': 'Turkish',
    'ts': 'Tsonga',
    'tt': 'Tatar',
    'tw': 'Twi',
    'ty': 'Tahitian',
    'ug': 'Uyghur',
    'uk': 'Ukrainian',
    'ur': 'Urdu',
    'uz': 'Uzbek',
    've': 'Venda',
    'vi': 'Vietnamese',
    'vo': 'Volapük',
    'wa': 'Walloon',
    'wo': 'Wolof',
    'xh': 'Xhosa',
    'yi': 'Yiddish',
    'yo': 'Yoruba',
    'za': 'Zhuang',
    'zu': 'Zulu',
}

# Sort languages alphabetically
sorted_languages = dict(sorted(LANGUAGES.items(), key=lambda item: item[1]))

def translate_action():
    input_text = text_input.get("1.0", tk.END).strip()
    selected_language = language_combobox.get()
    dest_lang = list(sorted_languages.keys())[list(sorted_languages.values()).index(selected_language)]

    if input_text:
        try:
            translated_text = translate_text(input_text, dest_lang)
            translated_label.config(text=translated_text)

            if speak_var.get():  # If "Speak" checkbox is checked
                speak_text(translated_text, dest_lang)
        except Exception as e:
            messagebox.showerror("Translation Error", f"An error occurred: {e}")
    else:
        messagebox.showwarning("Input Error", "Please enter text to translate.")

def start_gui():
    root = tk.Tk()
    root.title("Universal Translator")
    root.geometry("600x400")
    root.configure(bg="#f0f0f0")  # Light background color

    # Title Label
    title_label = ttk.Label(root, text="Universal Translator", font=("Arial", 20), background="#f0f0f0")
    title_label.pack(pady=10)

    # Text Input
    global text_input
    text_input = tk.Text(root, height=5, width=50, font=("Arial", 12), wrap=tk.WORD)
    text_input.pack(pady=10)

    # Language Selection
    global language_combobox
    language_combobox = ttk.Combobox(root, values=list(sorted_languages.values()), state="readonly", font=("Arial", 12))
    language_combobox.set("Select Language")
    language_combobox.pack(pady=5)

    # Speak Option
    global speak_var
    speak_var = tk.BooleanVar()
    speak_checkbox = ttk.Checkbutton(root, text="Speak translated text", variable=speak_var)
    speak_checkbox.pack(pady=5)

    # Translate Button
    translate_button = ttk.Button(root, text="Translate", command=translate_action)
    translate_button.pack(pady=10)

    # Translated Text Label
    global translated_label
    translated_label = ttk.Label(root, text="", wraplength=500, font=("Arial", 12), background="#f0f0f0")
    translated_label.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    start_gui()
