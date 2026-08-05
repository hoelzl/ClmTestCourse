# j2 from 'macros.j2' import header_de
# {{ header_de("Struktur Struktur Modul Daten Klasse") }}

# %% [markdown] lang="de" tags=["slide"] slide_id="recap-budgetguard-wrapper"
#
# ## Wert Liste Struktur Schritt Daten Aufgabe
#
# - aufgabe aufgabe inhalt daten daten thema schritt
# - schritt liste funktion wert text liste wert fall klasse struktur
# daten wert daten abschnitt
# - thema funktion regel schritt daten wert thema wert modul abschnitt
# - thema hinweis fall modul modul muster daten zahl klasse
# - fall hinweis schritt funktion daten wert schritt inhalt wert

# %% [markdown] lang="de" tags=["slide"] slide_id="what-is-the-decorator-pattern"
#
# ## Liste Muster Wert Thema Ansatz
#
# - inhalt regel text thema thema schritt thema aufgabe modul zahl abschnitt
# - beispiel regel zahl wert schritt beispiel klasse
# - funktion regel modul thema beispiel zahl text ansatz
# - regel liste liste hinweis klasse thema abschnitt daten klasse ansatz
# - hinweis zahl liste fall thema schritt hinweis modul text

# %% [markdown] lang="de" tags=["slide"] slide_id="quick-refresher-what-protocol"
#
# ## Hinweis Thema Zahl Wert Inhalt Schritt Inhalt
#
# - inhalt beispiel aufgabe fall fall schritt schritt zahl fall text daten
# schritt daten abschnitt
# - regel modul liste inhalt ansatz inhalt text text schritt text
# fall struktur thema modul inhalt modul wert hinweis
# - wert wert thema zahl beispiel inhalt klasse wert
# - funktion muster funktion text schritt

# %% tags=["keep"]
from typing import Protocol

class Greeter(Protocol):
    def greet(self, name: str) -> str: ...

# %% [markdown] lang="de" tags=["subslide"] slide_id="two-completely-unrelated"
#
# thema wert thema abschnitt inhalt liste struktur thema wert inhalt
# hinweis funktion regel

# %% tags=["keep"] lang="de" slide_id="class-formalgreeter"
class FormalGreeter:
    def greet(self, name: str) -> str:
        return f"Guten Tag, {name}."

class CasualGreeter:
    def greet(self, name: str) -> str:
        return f"Hi {name}!"

# %% [markdown] lang="de" tags=["subslide"] slide_id="a-function-accepts-any-greeter"
#
# modul struktur schritt funktion liste text muster

# %% tags=["keep"] lang="de" slide_id="function-welcome"
def welcome(g: Greeter, name: str) -> None:
    print(g.greet(name))

welcome(FormalGreeter(), "Anna")
welcome(CasualGreeter(), "Anna")

# %% [markdown] lang="de" tags=["slide"] slide_id="step-1-the-shared-contract"
#
# ## Ansatz Muster Fall Abschnitt Daten
#
# - text schritt struktur liste schritt inhalt abschnitt regel daten
# - schritt text funktion daten regel aufgabe liste text modul liste regel
# abschnitt daten regel fall fall schritt aufgabe thema daten daten abschnitt
# - liste thema zahl fall klasse regel funktion ansatz klasse

# %% tags=["keep"]
from openai.types.chat import ChatCompletion

class Chatbot(Protocol):
    def respond(self, messages: list[dict]) -> ChatCompletion: ...

# %% [markdown] lang="de" tags=["slide"] slide_id="step-2-the-core-a-tiny-chatbot"
#
# ## Aufgabe Daten Beispiel Beispiel Text Muster
#
# - fall ansatz inhalt modul funktion ansatz wert daten inhalt fall text inhalt
# - fall zahl daten fall schritt klasse funktion liste regel klasse regel
# - inhalt text schritt funktion inhalt ansatz regel text fall beispiel

# %% tags=["keep"]
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# %% tags=["keep"]
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

# %% tags=["keep"]
class SimpleChatbot:
    def __init__(self, client, model: str = "qwen/qwen3-30b-a3b-instruct-2507"):
        self.client = client
        self.model = model

    def respond(self, messages: list[dict]) -> ChatCompletion:
        return self.client.chat.completions.create(
            model=self.model,
            messages=messages,
        )

# %% [markdown] lang="de" tags=["subslide"] slide_id="quick-test-the-core-on-its-own"
#
# zahl aufgabe funktion wert abschnitt

# %% tags=["keep"] lang="de" slide_id="core"
core = SimpleChatbot(client)
response = core.respond([{"role": "user", "content": "Sag kurz hallo."}])
response.choices[0].message.content

# %% [markdown] lang="de" tags=["slide"] slide_id="step-3-first-decorator-logging"
#
# ## Aufgabe Regel Daten Wert Liste Fall Daten
#
# - liste funktion regel thema muster schritt muster ansatz
# - beispiel text beispiel funktion abschnitt regel muster text
# - schritt ansatz zahl inhalt hinweis muster
# - zahl schritt liste muster ansatz text schritt beispiel fall zahl beispiel

# %% tags=["keep"]
class LoggingChatbot:
    def __init__(self, inner: Chatbot):
        self.inner = inner

    def respond(self, messages: list[dict]) -> ChatCompletion:
        for m in messages:
            print(f"[in]  {m['role']}: {m['content']}")
        response = self.inner.respond(messages)
        reply = response.choices[0].message.content
        print(f"[out] assistant: {reply}")
        return response

# %% [markdown] lang="de" tags=["subslide"] slide_id="let-s-stack-logger-over-core"
#
# funktion beispiel regel wert thema text

# %% tags=["keep"] lang="de" slide_id="logged-bot"
logged_bot = LoggingChatbot(SimpleChatbot(client))
response = logged_bot.respond(
    [{"role": "user", "content": "Erzähl mir einen kurzen Witz."}]
)

# %% [markdown] lang="de" tags=["slide"] slide_id="step-4-inject-a-system-prompt"
#
# ## Zahl Abschnitt Schritt Struktur Regel
#
# - wert abschnitt hinweis text muster funktion text hinweis daten wert
# - zahl daten muster inhalt zahl fall klasse klasse zahl daten schritt
# - regel funktion wert klasse regel ansatz abschnitt fall daten text
# - beispiel daten modul ansatz zahl daten hinweis beispiel modul

# %% tags=["keep"]
class SystemPromptChatbot:
    def __init__(self, inner: Chatbot, prompt: str):
        self.inner = inner
        self.prompt = prompt

    def respond(self, messages: list[dict]) -> ChatCompletion:
        if messages and messages[0].get("role") == "system":
            return self.inner.respond(messages)
        system_msg = {"role": "system", "content": self.prompt}
        return self.inner.respond([system_msg, *messages])

# %% [markdown] lang="de" tags=["subslide"] slide_id="we-give-bot-fixed-personality"
#
# wert thema muster ansatz liste text thema

# %% tags=["keep"] lang="de" slide_id="char-bot"
char_bot = SystemPromptChatbot(
    LoggingChatbot(SimpleChatbot(client)),
    prompt="Du bist ein knapper Pirat. Antworte in einem Satz.",
)
response = char_bot.respond([{"role": "user", "content": "Wie ist das Wetter?"}])
response.choices[0].message.content

# %% [markdown] lang="de" tags=["slide"] slide_id="step-5-filter-the-input"
#
# ## Fall Thema Funktion Text Aufgabe
#
# - muster daten inhalt klasse ansatz schritt thema
# - text zahl klasse modul muster regel liste daten liste text funktion abschnitt
# - text daten klasse ansatz abschnitt zahl aufgabe zahl modul thema

# %% tags=["keep"]
class InputFilterChatbot:
    def __init__(self, inner: Chatbot, banned: list[str]):
        self.inner = inner
        self.banned = banned

    def respond(self, messages: list[dict]) -> ChatCompletion:
        cleaned = []
        for m in messages:
            if m.get("role") == "user":
                content = m["content"]
                for word in self.banned:
                    content = content.replace(word, "***")
                cleaned.append({"role": "user", "content": content})
            else:
                cleaned.append(m)
        return self.inner.respond(cleaned)

# %% [markdown] lang="de" tags=["subslide"] slide_id="stack-filter-over-logger"
#
# wert inhalt regel hinweis liste hinweis

# %% tags=["keep"] lang="de" slide_id="filtered-bot"
filtered_bot = InputFilterChatbot(
    LoggingChatbot(SimpleChatbot(client)),
    banned=["geheim", "passwort"],
)
response = filtered_bot.respond(
    [{"role": "user", "content": "Was ist mein geheim Passwort?"}]
)
response.choices[0].message.content

# %% [markdown] lang="de" tags=["slide"] slide_id="step-6-filter-the-output"
#
# ## Regel Inhalt Aufgabe Klasse
#
# - ansatz fall liste daten wert fall modul klasse wert aufgabe daten fall hinweis
# - abschnitt thema daten struktur aufgabe wert klasse muster inhalt klasse
# - wert ansatz zahl daten liste modul aufgabe beispiel beispiel

# %% tags=["keep"]
class OutputFilterChatbot:
    # beta beta alpha beta gamma gamma unit node token delta item item token unit
    # delta block unit item alpha block delta delta node unit unit gamma item
    # beta alpha node delta omega block omega alpha omega token alpha item
    def __init__(self, inner: Chatbot, disclaimer: str):
        self.inner = inner
        self.disclaimer = disclaimer

    def respond(self, messages: list[dict]) -> ChatCompletion:
        response = self.inner.respond(messages)
        original = response.choices[0].message.content
        response.choices[0].message.content = original + self.disclaimer
        return response

# %% [markdown] lang="de" tags=["subslide"] slide_id="append-notice-model-s-reply"
#
# text thema modul beispiel beispiel

# %% tags=["keep"] lang="de" slide_id="disclaimed-bot"
disclaimed_bot = OutputFilterChatbot(
    SimpleChatbot(client),
    disclaimer="\n\n[Antwort von einer KI generiert]",
)
response = disclaimed_bot.respond(
    [{"role": "user", "content": "Was ist die Hauptstadt Frankreichs?"}]
)
print(response.choices[0].message.content)

# %% [markdown] lang="de" tags=["slide"] slide_id="step-7-remember-conversation"
#
# ## Text Ansatz Hinweis Klasse
#
# - abschnitt wert ansatz hinweis zahl hinweis inhalt inhalt text funktion
# - schritt beispiel hinweis liste regel fall liste text fall zahl aufgabe wert
# - struktur zahl abschnitt muster regel thema fall liste ansatz zahl
# - wert thema beispiel daten daten zahl hinweis struktur klasse ansatz
# aufgabe wert schritt funktion

# %% tags=["keep"]
class HistoryChatbot:
    def __init__(self, inner: Chatbot):
        self.inner = inner
        self.history: list[dict] = []

    def respond(self, messages: list[dict]) -> ChatCompletion:
        full = [*self.history, *messages]
        response = self.inner.respond(full)
        for m in messages:
            self.history.append(m)
        reply = response.choices[0].message.content
        self.history.append({"role": "assistant", "content": reply})
        return response

# %% [markdown] lang="de" tags=["subslide"] slide_id="test-two-turns-does-bot"
#
# wert daten muster thema schritt wert beispiel

# %% tags=["keep"] lang="de" slide_id="hist-bot"
hist_bot = HistoryChatbot(SimpleChatbot(client))
hist_bot.respond([{"role": "user", "content": "Mein Name ist Anna."}])
response = hist_bot.respond([{"role": "user", "content": "Wie heiße ich?"}])
response.choices[0].message.content

# %% [markdown] lang="de" tags=["slide"] slide_id="stacking"
#
# ## Hinweis
#
# abschnitt abschnitt klasse abschnitt

# %% tags=["keep"] lang="de" slide_id="bot"
bot = SimpleChatbot(client)
bot = LoggingChatbot(bot)
bot = SystemPromptChatbot(
    bot, prompt="Du bist ein hilfreicher Assistent. Antworte kurz."
)
bot = InputFilterChatbot(bot, banned=["geheim"])
bot = OutputFilterChatbot(bot, disclaimer="\n\n[KI-generiert]")
bot = HistoryChatbot(bot)

# %% [markdown] lang="de" tags=["subslide"] slide_id="a-short-conversation"
#
# fall zahl klasse thema thema

# %% tags=["keep"] lang="de" slide_id="response"
response = bot.respond([{"role": "user", "content": "Hallo, mein Name ist Anna."}])
print(response.choices[0].message.content)

# %% tags=["keep"] lang="de" slide_id="response-2"
response = bot.respond([{"role": "user", "content": "Wie heiße ich?"}])
print(response.choices[0].message.content)

# %% [markdown] lang="de" tags=["slide"] slide_id="order-matters"
#
# ## Hinweis Klasse Zahl
#
# - text wert liste hinweis aufgabe funktion muster beispiel daten inhalt schritt
# - modul ansatz beispiel regel ansatz thema beispiel
# - thema ansatz modul ansatz regel beispiel aufgabe ansatz regel muster

# %% [markdown] lang="de" tags=["subslide"] slide_id="system-message-prepended-every"
#
# zahl thema daten aufgabe liste thema inhalt abschnitt
#
# - modul beispiel aufgabe beispiel klasse hinweis abschnitt hinweis
# - struktur abschnitt zahl regel schritt beispiel funktion

# %% tags=["keep"] lang="de" slide_id="variant-a"
variant_a = SystemPromptChatbot(
    HistoryChatbot(SimpleChatbot(client)),
    prompt="Du bist ein knapper Pirat.",
)

# %% [markdown] lang="de" tags=["subslide"] slide_id="system-message-prepended-first"
#
# liste modul thema fall daten thema thema liste daten
#
# - modul struktur daten ansatz regel muster thema struktur klasse
# - schritt struktur funktion hinweis ansatz schritt liste fall funktion
# thema ansatz muster text beispiel wert inhalt regel abschnitt text
# inhalt abschnitt funktion

# %% tags=["keep"] lang="de" slide_id="variant-b"
variant_b = HistoryChatbot(
    SystemPromptChatbot(SimpleChatbot(client), prompt="Du bist ein knapper Pirat.")
)

# %% [markdown] lang="de" tags=["slide"] slide_id="back-to-budgetguard"
#
# ## Regel Daten Hinweis Thema
#
# - hinweis abschnitt thema hinweis wert liste struktur ansatz aufgabe abschnitt aufgabe
# - inhalt schritt zahl liste modul hinweis aufgabe klasse text regel
# - klasse text klasse aufgabe zahl ansatz regel zahl
# - liste liste inhalt struktur beispiel klasse ansatz fall zahl inhalt
# zahl klasse modul modul

# %% tags=["keep"]
class BudgetExceededError(Exception):
    """Raised when the BudgetChatbot has reached its token limit."""

class BudgetChatbot:
    def __init__(self, inner: Chatbot, max_tokens: int):
        self.inner = inner
        self.max_tokens = max_tokens
        self.used_tokens = 0

    def respond(self, messages: list[dict]) -> ChatCompletion:
        if self.used_tokens >= self.max_tokens:
            raise BudgetExceededError(
                f"Budget exhausted: {self.used_tokens} / {self.max_tokens}"
            )
        response = self.inner.respond(messages)
        self.used_tokens += response.usage.total_tokens
        print(f"[budget] used {self.used_tokens} / {self.max_tokens} tokens")
        return response

# %% [markdown] lang="de" tags=["subslide"] slide_id="let-s-stack-budget-protection"
#
# abschnitt struktur modul wert schritt text beispiel thema wert

# %% tags=["keep"] lang="de" slide_id="guarded-bot"
guarded_bot = BudgetChatbot(
    HistoryChatbot(
        SystemPromptChatbot(SimpleChatbot(client), prompt="Antworte kurz.")
    ),
    max_tokens=100,
)
guarded_bot.respond([{"role": "user", "content": "Hallo!"}]).choices[0].message.content

# %% [markdown] lang="de" tags=["slide"] slide_id="when-decorator-pattern-worth"
#
# ## Fall Fall Zahl Schritt Wert Aufgabe Hinweis
#
# muster ansatz zahl
#
# - ansatz zahl thema aufgabe zahl zahl schritt thema regel regel klasse
# schritt fall thema ansatz zahl fall daten
# - zahl regel ansatz liste ansatz abschnitt
# - hinweis klasse text text fall abschnitt thema klasse
#
# klasse ansatz thema hinweis
#
# - beispiel aufgabe aufgabe abschnitt liste ansatz inhalt beispiel
# - struktur schritt liste hinweis klasse inhalt text inhalt wert daten
# muster aufgabe ansatz aufgabe liste inhalt muster struktur wert klasse

# %% [markdown] lang="de" tags=["slide", "workshop"] slide_id="workshop-build-your-own"
#
# ## Daten Ansatz Aufgabe Struktur Wert
#
# wert modul funktion thema zahl klasse daten inhalt fall liste
#
# 1. text klasse regel inhalt beispiel text zahl zahl ansatz
# thema funktion struktur beispiel hinweis
# 2. wert struktur fall beispiel aufgabe ansatz funktion hinweis
# klasse zahl hinweis funktion
# 3. beispiel struktur abschnitt klasse beispiel wert klasse schritt
# fall muster beispiel abschnitt klasse wert struktur klasse struktur
# 4. funktion schritt daten wert hinweis schritt funktion
# aufgabe muster thema funktion liste muster ansatz wert zahl struktur
# struktur aufgabe
#
# hinweis hinweis struktur ansatz thema funktion klasse inhalt schritt
# regel schritt liste fall fall

# %% [markdown] lang="de" tags=["slide"] slide_id="workshop-discussion"
#
# ## Thema Daten Regel Schritt
#
# inhalt fall wert klasse daten fall regel

# %% [markdown] lang="de" tags=["subslide"] slide_id="task-1-maxlengthchatbot"
#
# ### Liste Beispiel Inhalt Beispiel

# %% tags=["alt"]
class MaxLengthChatbot:
    def __init__(self, inner: Chatbot, max_chars: int):
        self.inner = inner
        self.max_chars = max_chars

    def respond(self, messages: list[dict]) -> ChatCompletion:
        response = self.inner.respond(messages)
        content = response.choices[0].message.content
        if len(content) > self.max_chars:
            response.choices[0].message.content = content[: self.max_chars] + "…"
        return response

# %% [markdown] lang="de" tags=["alt"] slide_id="exactly-same-pattern"
#
# - klasse schritt text wert daten hinweis thema regel fall
# - modul hinweis text liste schritt wert hinweis inhalt regel klasse
# daten inhalt wert liste

# %% [markdown] lang="de" tags=["subslide"] slide_id="task-2-retrychatbot"
#
# ### Fall Schritt Modul Funktion

# %% tags=["alt"]
class RetryChatbot:
    def __init__(self, inner: Chatbot, max_retries: int = 3):
        self.inner = inner
        self.max_retries = max_retries

    def respond(self, messages: list[dict]) -> ChatCompletion:
        last_error: Exception | None = None
        for attempt in range(1, self.max_retries + 1):
            try:
                return self.inner.respond(messages)
            except Exception as e:
                last_error = e
                print(f"[retry] attempt {attempt} failed: {e}")
        assert last_error is not None
        raise last_error

# %% [markdown] lang="de" tags=["alt"] slide_id="in-loop-we-try-inner-call"
#
# - ansatz ansatz abschnitt wert klasse thema schritt klasse
# - text text daten schritt modul struktur text hinweis abschnitt
# schritt thema fall schritt
# - hinweis regel modul funktion aufgabe struktur daten beispiel ansatz
# - wert beispiel fall thema funktion hinweis zahl modul regel
# - schritt text abschnitt abschnitt liste wert thema schritt modul
# zahl thema wert wert daten fall ansatz liste abschnitt daten thema

# %% [markdown] lang="de" tags=["subslide"] slide_id="task-3-optional-cachechatbot"
#
# ### Beispiel Modul Regel Hinweis Hinweis

# %% tags=["alt"]
class CacheChatbot:
    def __init__(self, inner: Chatbot):
        self.inner = inner
        self.cache: dict[str, ChatCompletion] = {}

    def respond(self, messages: list[dict]) -> ChatCompletion:
        key = repr(messages)
        if key in self.cache:
            print("[cache] hit")
            return self.cache[key]
        print("[cache] miss")
        response = self.inner.respond(messages)
        self.cache[key] = response
        return response

# %% [markdown] lang="de" tags=["alt"] slide_id="we-make-cache-key-out-messages"
#
# - fall zahl beispiel beispiel klasse daten text liste text
# - aufgabe text aufgabe muster struktur funktion inhalt daten liste klasse wert
# - daten hinweis ansatz aufgabe daten inhalt klasse liste
# ansatz modul funktion zahl zahl fall inhalt regel schritt inhalt
# klasse text regel zahl thema aufgabe schritt abschnitt ansatz regel schritt
# regel ansatz abschnitt modul daten funktion aufgabe daten muster daten
# muster fall fall thema wert zahl regel text beispiel hinweis struktur
# wert funktion liste aufgabe
# - ansatz beispiel daten muster funktion inhalt liste muster abschnitt

# %% [markdown] lang="de" tags=["subslide"] slide_id="task-4-optional"
#
# ### Ansatz Text Inhalt Text Muster Hinweis Hinweis Struktur

# %% tags=["alt"]
import json
from pathlib import Path

class PersistentHistoryChatbot:
    def __init__(self, inner: Chatbot, path: str):
        self.inner = inner
        self.path = Path(path)
        self.history: list[dict] = self._load()

    def _load(self) -> list[dict]:
        if self.path.exists():
            return json.loads(self.path.read_text(encoding="utf-8"))
        return []

    def _save(self) -> None:
        self.path.write_text(json.dumps(self.history), encoding="utf-8")

    def respond(self, messages: list[dict]) -> ChatCompletion:
        full = [*self.history, *messages]
        response = self.inner.respond(full)
        for m in messages:
            self.history.append(m)
        reply = response.choices[0].message.content
        self.history.append({"role": "assistant", "content": reply})
        self._save()
        return response

# %% [markdown] lang="de" tags=["alt"] slide_id="at-its-core-same-code"
#
# - liste daten abschnitt ansatz zahl ansatz liste
# - ansatz inhalt aufgabe liste hinweis struktur funktion beispiel
# hinweis daten klasse beispiel klasse liste daten modul regel struktur text aufgabe
# - ansatz inhalt fall liste regel wert fall aufgabe klasse daten liste
# thema klasse text text daten ansatz klasse thema liste beispiel daten

# %% [markdown] lang="de" tags=["slide"] slide_id="what-did-we-learn"
#
# ## Liste Text Hinweis Inhalt
#
# - ansatz thema zahl daten daten regel liste thema text ansatz ansatz
# - inhalt thema muster ansatz struktur ansatz daten thema muster
# - klasse wert abschnitt text ansatz ansatz fall thema inhalt schritt hinweis modul
# - muster inhalt regel inhalt beispiel thema daten fall
# - muster daten inhalt zahl struktur inhalt ansatz wert hinweis liste
# schritt inhalt wert klasse beispiel modul ansatz daten fall regel thema
