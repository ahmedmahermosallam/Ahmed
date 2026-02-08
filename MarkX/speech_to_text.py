import speech_recognition as sr

recognizer = sr.Recognizer()

def record_voice(prompt="🎙 I'm listening, sir..."):
    """
    Blocking call.
    Listens once and returns recognized sentence as string.
    Returns empty string on failure.
    """

    print(prompt)

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.4)

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=7
            )
        except sr.WaitTimeoutError:
            return ""

    try:
        text = recognizer.recognize_google(audio)
        print("👤 You:", text)
        return text

    except sr.UnknownValueError:
        return ""

    except sr.RequestError as e:
        print("Speech recognition error:", e)
        return ""
