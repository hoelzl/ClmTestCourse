# j2 from 'macros.j2' import header_en
# {{ header_en("Step Hint Content List Task Example Topic") }}

# %% [markdown] lang="en" tags=["slide"] slide_id="recap-budgetguard-wrapper"
#
# ## Content Case Module Number Task
#
# - value task topic function number data
# - list structure case topic structure module pattern step pattern rule
# data value data section
# - topic content example rule pattern pattern case rule pattern
# - section case module list structure section structure
# - approach content rule example hint structure text text data list

# %% [markdown] lang="en" tags=["slide"] slide_id="what-is-the-decorator-pattern"
#
# ## Case Class List List Section Value
#
# - rule number function list step approach class content data number
# - section data pattern module step class function module
# - example pattern case function list pattern module value text step
# - section class hint module value data task step topic structure
# - pattern content pattern case task class number

# %% [markdown] lang="en" tags=["slide"] slide_id="quick-refresher-what-protocol"
#
# ## Approach Example Function Module Text
#
# - case section example example topic list hint list function section
# structure pattern list
# - function number pattern rule structure task example list rule
# number approach pattern value rule section list
# - task task pattern content function number example
# - structure class topic number

# %% tags=["keep"]
from typing import Protocol

class Greeter(Protocol):
    def greet(self, name: str) -> str: ...

# %% [markdown] lang="en" tags=["subslide"] slide_id="two-completely-unrelated"
#
# data case module pattern section class topic list structure case
# approach number hint list

# %% tags=["keep"] lang="en" slide_id="class-formalgreeter"
class FormalGreeter:
    def greet(self, name: str) -> str:
        return f"Good day, {name}."

class CasualGreeter:
    def greet(self, name: str) -> str:
        return f"Hi {name}!"

# %% [markdown] lang="en" tags=["subslide"] slide_id="a-function-accepts-any-greeter"
#
# class rule section text data task content

# %% tags=["keep"] lang="en" slide_id="function-welcome"
def welcome(g: Greeter, name: str) -> None:
    print(g.greet(name))

welcome(FormalGreeter(), "Anna")
welcome(CasualGreeter(), "Anna")

# %% [markdown] lang="en" tags=["slide"] slide_id="step-1-the-shared-contract"
#
# ## Module Step Number Rule Step
#
# - structure text rule example case text text example pattern value
# - section hint class module class class class rule case example task
# list task function case number pattern task rule section content
# - rule topic step topic list pattern value class example

# %% tags=["keep"]
from openai.types.chat import ChatCompletion

class Chatbot(Protocol):
    def respond(self, messages: list[dict]) -> ChatCompletion: ...

# %% [markdown] lang="en" tags=["slide"] slide_id="step-2-the-core-a-tiny-chatbot"
#
# ## Step Hint List Module Section Section
#
# - text section text pattern example data rule number pattern topic case
# - structure structure module module pattern list section
# - list module text number data hint example section value value class data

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="quick-test-the-core-on-its-own"
#
# step task approach data class function

# %% tags=["keep"] lang="en" slide_id="core"
core = SimpleChatbot(client)
response = core.respond([{"role": "user", "content": "Say hi briefly."}])
response.choices[0].message.content

# %% [markdown] lang="en" tags=["slide"] slide_id="step-3-first-decorator-logging"
#
# ## Content Step Text Function Number Rule
#
# - topic step module example step function
# - text module number rule section structure section structure
# - list module step function task text
# - section class structure approach value value list content function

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="let-s-stack-logger-over-core"
#
# function step data value task value text

# %% tags=["keep"] lang="en" slide_id="logged-bot"
logged_bot = LoggingChatbot(SimpleChatbot(client))
response = logged_bot.respond(
    [{"role": "user", "content": "Tell me a short joke."}]
)

# %% [markdown] lang="en" tags=["slide"] slide_id="step-4-inject-a-system-prompt"
#
# ## Pattern Module Number Approach
#
# - data task hint task data task task number content module text hint
# - step case data function structure content approach
# - text value content value structure topic content approach
# - content hint task content content topic example data pattern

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="we-give-bot-fixed-personality"
#
# structure rule data content section

# %% tags=["keep"] lang="en" slide_id="char-bot"
char_bot = SystemPromptChatbot(
    LoggingChatbot(SimpleChatbot(client)),
    prompt="You are a terse pirate. Answer in one sentence.",
)
response = char_bot.respond([{"role": "user", "content": "How's the weather?"}])
response.choices[0].message.content

# %% [markdown] lang="en" tags=["slide"] slide_id="step-5-filter-the-input"
#
# ## Approach Hint List Approach
#
# - number list content task approach value data
# - example section text topic class text step module task rule module
# - structure hint pattern content pattern content case example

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="stack-filter-over-logger"
#
# structure list module value number

# %% tags=["keep"] lang="en" slide_id="filtered-bot"
filtered_bot = InputFilterChatbot(
    LoggingChatbot(SimpleChatbot(client)),
    banned=["secret", "password"],
)
response = filtered_bot.respond(
    [{"role": "user", "content": "What is my secret password?"}]
)
response.choices[0].message.content

# %% [markdown] lang="en" tags=["slide"] slide_id="step-6-filter-the-output"
#
# ## List Example Pattern List
#
# - case structure approach text data example class list task list class approach
# - section list section example list approach example task
# - rule value number number function approach function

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="append-notice-model-s-reply"
#
# pattern content example module section

# %% tags=["keep"] lang="en" slide_id="disclaimed-bot"
disclaimed_bot = OutputFilterChatbot(
    SimpleChatbot(client),
    disclaimer="\n\n[Answer generated by an AI]",
)
response = disclaimed_bot.respond(
    [{"role": "user", "content": "What is the capital of France?"}]
)
print(response.choices[0].message.content)

# %% [markdown] lang="en" tags=["slide"] slide_id="step-7-remember-conversation"
#
# ## Data Hint Topic Content Text Step
#
# - value value data function step value function value rule
# - class class module case value hint module approach
# - structure step list function text section example task step task
# - section module value approach text list example module step structure
# content case module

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="test-two-turns-does-bot"
#
# topic value example function topic rule function

# %% tags=["keep"] lang="en" slide_id="hist-bot"
hist_bot = HistoryChatbot(SimpleChatbot(client))
hist_bot.respond([{"role": "user", "content": "My name is Anna."}])
response = hist_bot.respond([{"role": "user", "content": "What is my name?"}])
response.choices[0].message.content

# %% [markdown] lang="en" tags=["slide"] slide_id="stacking"
#
# ## Value Section
#
# data topic structure pattern function

# %% tags=["keep"] lang="en" slide_id="bot"
bot = SimpleChatbot(client)
bot = LoggingChatbot(bot)
bot = SystemPromptChatbot(
    bot, prompt="You are a helpful assistant. Answer briefly."
)
bot = InputFilterChatbot(bot, banned=["secret"])
bot = OutputFilterChatbot(bot, disclaimer="\n\n[AI-generated]")
bot = HistoryChatbot(bot)

# %% [markdown] lang="en" tags=["subslide"] slide_id="a-short-conversation"
#
# list value value step

# %% tags=["keep"] lang="en" slide_id="response"
response = bot.respond([{"role": "user", "content": "Hello, my name is Anna."}])
print(response.choices[0].message.content)

# %% tags=["keep"] lang="en" slide_id="response-2"
response = bot.respond([{"role": "user", "content": "What is my name?"}])
print(response.choices[0].message.content)

# %% [markdown] lang="en" tags=["slide"] slide_id="order-matters"
#
# ## Text Number Hint
#
# - approach data module list structure module pattern value class step
# - function step class value approach step hint value
# - number hint class topic structure module hint case task

# %% [markdown] lang="en" tags=["subslide"] slide_id="system-message-prepended-every"
#
# approach step section class text text text list step
#
# - topic rule function data approach data task rule
# - example number class text structure class

# %% tags=["keep"] lang="en" slide_id="variant-a"
variant_a = SystemPromptChatbot(
    HistoryChatbot(SimpleChatbot(client)),
    prompt="You are a terse pirate.",
)

# %% [markdown] lang="en" tags=["subslide"] slide_id="system-message-prepended-first"
#
# example hint list list data class topic data number
#
# - step list list class hint function text module function
# - task value step section task list approach text number rule topic
# list step text number approach section function data topic rule value
# structure example function

# %% tags=["keep"] lang="en" slide_id="variant-b"
variant_b = HistoryChatbot(
    SystemPromptChatbot(SimpleChatbot(client), prompt="You are a terse pirate.")
)

# %% [markdown] lang="en" tags=["slide"] slide_id="back-to-budgetguard"
#
# ## Rule Rule Function
#
# - list case section text structure function approach approach number module
# - class module structure hint structure function list content number
# - topic rule value step value function case hint module
# - pattern number value hint example data step text step value example
# class class value module text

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="let-s-stack-budget-protection"
#
# hint class topic step topic task approach data text module list

# %% tags=["keep"] lang="en" slide_id="guarded-bot"
guarded_bot = BudgetChatbot(
    HistoryChatbot(
        SystemPromptChatbot(SimpleChatbot(client), prompt="Answer briefly.")
    ),
    max_tokens=100,
)
guarded_bot.respond([{"role": "user", "content": "Hello!"}]).choices[0].message.content

# %% [markdown] lang="en" tags=["slide"] slide_id="when-decorator-pattern-worth"
#
# ## Step Text Hint Hint Section Data Text Hint
#
# value step rule
#
# - data value step task module hint module approach section class
# hint task class function approach content
# - hint module approach number section
# - content list class list topic section hint
#
# step data class class
#
# - list value class rule module topic list approach value
# - list section section text function function example data function
# value module module module module example structure text pattern

# %% [markdown] lang="en" tags=["slide", "workshop"] slide_id="workshop-build-your-own"
#
# ## Pattern Number Topic Topic List Module
#
# pattern hint module example step example section
#
# 1. data value function section section approach number pattern
# section value task structure data task
# 2. section function content function section task number approach
# case pattern structure
# 3. topic module number number class case case text module text rule
# approach text structure section section topic case number
# 4. hint topic number rule list task task step data step
# number content structure step structure function data hint task
#
# section content pattern value data topic pattern list function number
# approach data

# %% [markdown] lang="en" tags=["slide"] slide_id="workshop-discussion"
#
# ## List Value Rule Step
#
# task hint section pattern rule number

# %% [markdown] lang="en" tags=["subslide"] slide_id="task-1-maxlengthchatbot"
#
# ### Function Structure Step Content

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

# %% [markdown] lang="en" tags=["alt"] slide_id="exactly-same-pattern"
#
# - rule structure topic text task class text step content
# - content content value structure step value topic structure example
# module number section class

# %% [markdown] lang="en" tags=["subslide"] slide_id="task-2-retrychatbot"
#
# ### Task Approach Function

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

# %% [markdown] lang="en" tags=["alt"] slide_id="in-loop-we-try-inner-call"
#
# - text case class approach case function number value
# - approach case function function example structure section content function
# - list class function value list hint text function
# - content class data function topic case step section
# - step function topic class number approach case list step number
# section class case example example structure structure

# %% [markdown] lang="en" tags=["subslide"] slide_id="task-3-optional-cachechatbot"
#
# ### Pattern Data Value Section Step Structure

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

# %% [markdown] lang="en" tags=["alt"] slide_id="we-make-cache-key-out-messages"
#
# - structure section module hint number module example
# - list case content class structure list text example example
# - text section example pattern example example example content task
# rule structure class task content structure case value case number
# module text example function structure text function class value
# approach value structure text module section content step case value
# function value topic value class case
# - case module data structure content text value section

# %% [markdown] lang="en" tags=["subslide"] slide_id="task-4-optional"
#
# ### Section Text Example Text Task Number Data Example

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

# %% [markdown] lang="en" tags=["alt"] slide_id="at-its-core-same-code"
#
# - list topic number step content class case topic
# - task approach step value function rule task data function module
# case approach approach case example topic structure
# - example task section class class rule step function function
# step number content list approach content class text number

# %% [markdown] lang="en" tags=["slide"] slide_id="what-did-we-learn"
#
# ## Module Task Topic
#
# - data number function value approach step function module
# - value example approach topic structure pattern pattern
# - topic module data module pattern task rule task module class list
# content step hint class example
# - section content class module content topic
# - module pattern text section data hint task example function
# example case pattern example list section rule section topic value
