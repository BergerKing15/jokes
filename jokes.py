import pyjokes
lang=input("Enter the language code (e.g., 'en' for English, 'es' for Spanish, etc): ")
if lang not in ["en","es","de","fr","it","pt"]:
    print("Invalid input. Defaulting to 'en'.")
    lang="en"
jokes_type=input("Enter the type of joke you want (all/neutral/chuck): ")
if jokes_type not in ["all","neutral","chuck","nerdy"]:
    print("Invalid input. Defaulting to 'all'.")
    jokes_type="all"
jokes = pyjokes.get_jokes(language=lang, category=jokes_type)
for i in range(5):
    print(i+1,".",jokes[i],"\n")