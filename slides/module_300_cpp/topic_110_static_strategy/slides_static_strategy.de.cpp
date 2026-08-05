// omega omega token delta
// j2 from 'macros.j2' import header_de
// {{ header_de("Wert Thema Zahl Fall Fall Wert") }}

// %% [markdown] lang="de" tags=["voiceover"] slide_id="hello-welcome-video-static"
//
// - abschnitt struktur fall klasse hinweis aufgabe liste thema wert muster fall
// - klasse struktur schritt struktur klasse hinweis struktur
// - ansatz muster text schritt fall beispiel klasse modul struktur beispiel
// beispiel thema abschnitt zahl schritt ansatz text klasse struktur text text
// beispiel inhalt hinweis ansatz aufgabe schritt struktur schritt
// - zahl abschnitt ansatz zahl fall beispiel klasse modul abschnitt
// modul modul fall wert schritt daten ansatz muster schritt muster schritt funktion
// zahl ansatz
// fall thema hinweis aufgabe struktur aufgabe

// %% [markdown] lang="de" tags=["subslide"] slide_id="intent-of-the-strategy-pattern"
//
// ### Beispiel Klasse Wert Aufgabe
//
// - liste funktion ansatz beispiel abschnitt text daten
// - ansatz thema muster struktur beispiel aufgabe schritt

// %% [markdown] lang="de" tags=["voiceover"] slide_id="let-s-briefly-review-why-we"
//
// - text regel klasse beispiel abschnitt text regel thema daten hinweis
// thema ansatz thema aufgabe aufgabe schritt inhalt
// funktion modul text struktur funktion aufgabe schritt funktion regel
// schritt regel abschnitt schritt struktur modul schritt inhalt daten
// thema funktion text funktion schritt klasse struktur

// %% [markdown] lang="de" tags=["slide"] slide_id="motivation-strategy-pattern"
//
// ### Text Ansatz Daten Hinweis Inhalt Abschnitt
//
// - funktion abschnitt

// %% [markdown] lang="de" tags=["voiceover"] slide_id="as-motivation-we-used-text"
//
// - klasse zahl liste ansatz liste abschnitt regel thema text
// muster text schritt beispiel schritt funktion struktur inhalt funktion abschnitt
// aufgabe modul muster wert ansatz schritt wert regel text liste klasse

// %% [markdown] lang="de" tags=["subslide"] slide_id="structure-strategy-pattern"
//
// ## Liste Schritt Beispiel Fall Struktur
//
// klasse text klasse muster zahl
// ansatz daten beispiel schritt modul wert abschnitt

// %% [markdown] lang="de" tags=["voiceover"] slide_id="before-we-start-static"
//
// - klasse inhalt fall abschnitt thema text hinweis liste modul aufgabe aufgabe
// struktur hinweis regel text ansatz klasse klasse
// - klasse muster beispiel muster klasse beispiel
// beispiel modul inhalt regel muster abschnitt fall zahl funktion regel thema
// zahl aufgabe
// hinweis beispiel regel klasse fall daten daten struktur daten thema schritt
// klasse aufgabe beispiel klasse funktion thema
// struktur struktur daten abschnitt modul hinweis struktur wert ansatz thema zahl
// funktion wert ansatz liste zahl muster wert modul struktur schritt schritt ansatz
// modul struktur inhalt
// - fall schritt funktion thema abschnitt zahl aufgabe beispiel ansatz regel abschnitt
// zahl muster beispiel muster
// - hinweis funktion funktion funktion thema modul modul zahl schritt
// abschnitt thema hinweis wert schritt ansatz abschnitt thema hinweis beispiel
// wert daten struktur wert inhalt inhalt text ansatz struktur
// zahl modul zahl klasse inhalt thema wert ansatz schritt hinweis
// klasse wert ansatz aufgabe aufgabe liste regel fall hinweis muster liste
// regel thema funktion
// aufgabe ansatz beispiel
// - abschnitt inhalt modul text liste
// - klasse wert muster daten liste wert zahl hinweis schritt abschnitt funktion
// - beispiel wert fall daten muster text liste muster
// fall text schritt modul wert fall wert muster beispiel modul
// liste schritt thema beispiel funktion modul modul abschnitt beispiel
// aufgabe fall abschnitt abschnitt fall abschnitt abschnitt
// - funktion aufgabe schritt modul schritt modul modul
// inhalt klasse funktion zahl modul inhalt schritt fall muster schritt aufgabe
// muster daten beispiel schritt liste wert liste struktur wert
// - abschnitt thema muster abschnitt aufgabe ansatz fall klasse beispiel schritt
// text modul zahl schritt hinweis text ansatz wert hinweis klasse liste
// abschnitt daten klasse inhalt
// zahl inhalt fall regel thema funktion struktur abschnitt
// - inhalt modul text thema modul ansatz fall thema zahl inhalt daten thema
// thema text muster modul funktion hinweis
// liste schritt abschnitt struktur text text fall klasse fall abschnitt daten
// abschnitt struktur aufgabe struktur inhalt regel abschnitt fall zahl thema
// daten abschnitt klasse funktion thema fall ansatz schritt inhalt
// - ansatz zahl daten zahl zahl daten hinweis struktur klasse abschnitt
// aufgabe aufgabe ansatz text text
// - funktion thema thema hinweis klasse inhalt funktion aufgabe inhalt ansatz
// aufgabe wert
// - text abschnitt inhalt abschnitt thema muster struktur beispiel klasse hinweis
// beispiel thema daten thema

// %% tags=["subslide", "keep"] slide_id="include"
#include <iostream>

// %% tags=["keep"]
class Strategy
{
public:
    Strategy() = default;
    virtual ~Strategy() = default;

    virtual std::string AlgorithmInterface(int dataForAlgorithm) = 0;
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-classic-strategy"
//
// - text regel regel hinweis aufgabe ansatz zahl
// inhalt schritt struktur regel liste zahl fall modul text daten
// beispiel ansatz klasse schritt muster wert wert daten klasse
// - ansatz text abschnitt schritt schritt struktur zahl abschnitt hinweis
// wert zahl hinweis klasse
// inhalt funktion hinweis daten modul klasse beispiel
// daten thema thema beispiel regel liste schritt regel beispiel
// zahl modul aufgabe text modul fall beispiel wert aufgabe inhalt thema ansatz
// thema ansatz funktion zahl wert wert thema text struktur

// %% tags=["subslide", "keep"] slide_id="include-2"
#include <memory>

// %% tags=["keep"]
class Context
{
public:
    Context(std::unique_ptr<Strategy> strategy) : strategy_(std::move(strategy)) {}

    std::string ContextInterface()
    {
        return strategy_->AlgorithmInterface(myDataForAlgorithm_);
    }

    void SetStrategy(std::unique_ptr<Strategy> strategy)
    {
        strategy_ = std::move(strategy);
    }

private:
    std::unique_ptr<Strategy> strategy_;
    int myDataForAlgorithm_{42};
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="we-have-already-discussed"
//
// - modul klasse muster zahl modul abschnitt fall muster abschnitt funktion inhalt
// inhalt daten
// abschnitt abschnitt struktur struktur hinweis hinweis
// - modul text muster inhalt muster fall beispiel ansatz abschnitt abschnitt
// muster regel regel
// ansatz schritt thema wert inhalt zahl text aufgabe fall daten daten fall liste
// klasse beispiel liste aufgabe
// zahl modul muster aufgabe text abschnitt liste muster

// %% tags=["keep", "subslide"] slide_id="class-concretestrategya-public"
class ConcreteStrategyA : public Strategy
{
public:
    std::string AlgorithmInterface(int dataForAlgorithm) override
    {
        return "Strategy A";
    }
};

// %% tags=["keep"]
class ConcreteStrategyB : public Strategy
{
public:
    std::string AlgorithmInterface(int dataForAlgorithm) override
    {
        return "Strategy B";
    }
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="the-concrete-strategies"
//
// - modul abschnitt beispiel inhalt funktion fall modul schritt fall zahl schritt
// beispiel thema funktion fall hinweis struktur
// struktur daten fall funktion hinweis schritt daten inhalt aufgabe

// %% tags=["keep", "subslide"] slide_id="context-std-make-unique"
Context context{std::make_unique<ConcreteStrategyA>()};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-we-see-classic-pattern"
//
// - funktion modul regel inhalt abschnitt zahl thema
// ansatz klasse liste schritt liste muster wert fall muster

// %% tags=["keep"]
std::cout << context.ContextInterface() << "\n";

// %% [markdown] lang="de" tags=["voiceover"] slide_id="if-we-now-call-member-function"
//
// - ansatz inhalt inhalt modul klasse text wert text schritt zahl funktion hinweis
// hinweis inhalt ansatz
// - text thema modul liste aufgabe klasse hinweis

// %% tags=["keep"]
context.SetStrategy(std::make_unique<ConcreteStrategyB>());

// %% [markdown] lang="de" tags=["voiceover"] slide_id="then-we-exchange-strategy"
//
// - text modul hinweis muster aufgabe schritt ansatz text text modul thema ansatz
// - inhalt thema beispiel schritt struktur liste beispiel wert fall abschnitt
// daten wert

// %% tags=["keep"]
std::cout << context.ContextInterface() << "\n";

// %% [markdown] lang="de" tags=["voiceover"] slide_id="and-if-we-call"
//
// - aufgabe daten modul struktur text klasse beispiel beispiel funktion modul
// funktion thema hinweis
// - hinweis regel wert regel hinweis funktion klasse

// %% [markdown] lang="de" tags=["subslide"] slide_id="static-strategy-pattern-policy"
//
// ### Regel Aufgabe Daten Abschnitt Liste Liste Ansatz
//
// - hinweis inhalt klasse daten thema modul beispiel thema daten
// - schritt beispiel abschnitt wert wert beispiel
// - text daten modul fall abschnitt abschnitt inhalt struktur
// - ansatz hinweis text abschnitt hinweis

// %% [markdown] lang="de" tags=["voiceover"] slide_id="the-most-common-variant-static"
//
// - klasse schritt aufgabe struktur hinweis abschnitt muster wert daten fall regel
// regel text abschnitt aufgabe
// - thema fall text text ansatz klasse funktion zahl hinweis inhalt wert
// - struktur hinweis funktion text wert aufgabe abschnitt schritt schritt
// - muster fall funktion aufgabe modul aufgabe beispiel funktion liste muster struktur
// regel thema modul
// klasse regel modul regel hinweis schritt wert abschnitt abschnitt klasse
// hinweis inhalt liste aufgabe struktur ansatz daten fall modul
// text schritt regel liste inhalt inhalt wert abschnitt hinweis zahl
// ansatz liste schritt funktion
// - funktion hinweis zahl aufgabe modul fall abschnitt funktion abschnitt
// zahl daten

// %% tags=["keep", "subslide"] slide_id="class-concretestaticstrategya"
class ConcreteStaticStrategyA
{
public:
    static std::string AlgorithmInterface(int dataForAlgorithm)
    {
        return "Static Strategy A";
    }
};

// %% tags=["keep"]
class ConcreteStaticStrategyB
{
public:
    static std::string AlgorithmInterface(int dataForAlgorithm)
    {
        return "Static Strategy B";
    }
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-two-concrete-strategies"
//
// - regel zahl muster ansatz beispiel abschnitt abschnitt klasse
// text text text daten abschnitt fall muster fall daten daten
// klasse ansatz thema wert abschnitt inhalt thema wert
// - modul inhalt thema daten ansatz hinweis wert klasse daten hinweis modul aufgabe
// abschnitt thema klasse fall regel modul modul ansatz
// ansatz zahl inhalt liste fall abschnitt funktion daten muster daten klasse
// text muster liste text
// hinweis ansatz zahl ansatz regel aufgabe hinweis beispiel aufgabe muster daten
// thema muster wert muster beispiel ansatz muster inhalt funktion inhalt

// %% tags=["keep", "subslide"] slide_id="template"
template <typename ConcreteStrategy>
class StaticContext
{
public:
    std::string ContextInterface()
    {
        return ConcreteStrategy::AlgorithmInterface(myDataForAlgorithm_);
    }

private:
    int myDataForAlgorithm_{42};
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="the-context-now-template-class"
//
// - text regel modul text aufgabe zahl text fall
// struktur klasse daten text aufgabe klasse
// zahl thema schritt zahl regel funktion modul beispiel inhalt wert fall inhalt
// zahl funktion text hinweis schritt ansatz muster
// klasse zahl beispiel wert zahl muster funktion muster
// liste inhalt zahl muster liste regel funktion struktur beispiel thema
// hinweis inhalt liste aufgabe struktur ansatz daten fall modul
// - klasse abschnitt modul zahl inhalt abschnitt struktur funktion schritt
// zahl regel schritt aufgabe zahl muster aufgabe hinweis wert

// %% tags=["keep", "subslide"] slide_id="staticcontext-staticcontexta"
StaticContext<ConcreteStaticStrategyA> staticContextA;

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-we-now-see-static-pattern"
//
// - regel hinweis aufgabe klasse aufgabe regel
// - schritt thema schritt abschnitt inhalt text daten hinweis
// text liste beispiel wert abschnitt struktur inhalt liste hinweis aufgabe ansatz

// %% tags=["keep"]
std::cout << staticContextA.ContextInterface() << "\n";

// %% [markdown] lang="de" tags=["voiceover"] slide_id="if-we-now-call"
//
// - abschnitt aufgabe hinweis wert thema modul abschnitt struktur ansatz
// thema abschnitt
// - klasse struktur liste wert struktur beispiel ansatz wert
// - text regel thema wert fall inhalt schritt funktion thema klasse inhalt wert

// %% tags=["keep"]
StaticContext<ConcreteStaticStrategyB> staticContextB;

// %% [markdown] lang="de" tags=["voiceover"] slide_id="we-can-no-longer-exchange"
//
// - fall hinweis daten schritt struktur modul thema wert thema text aufgabe
// wert klasse inhalt liste aufgabe schritt klasse
// - ansatz funktion thema modul ansatz schritt daten struktur hinweis
// inhalt aufgabe thema

// %% tags=["keep"]
std::cout << staticContextB.ContextInterface() << "\n";

// %% [markdown] lang="de" tags=["voiceover"] slide_id="the-new-strategy-now-returns"
//
// - schritt modul klasse struktur text funktion abschnitt inhalt regel text
// struktur muster zahl beispiel beispiel modul daten hinweis abschnitt regel
// zahl struktur beispiel struktur muster zahl abschnitt

// %% [markdown] lang="de" tags=["subslide"] slide_id="comparison-classic-vs-static"
//
// ### Wert Thema Struktur Muster Text Inhalt Text Text Fall
//
// modul schritt liste text daten liste
// aufgabe abschnitt aufgabe daten struktur
// inhalt daten liste funktion hinweis wert muster struktur ansatz schritt zahl struktur
// daten fall zahl thema regel regel regel zahl thema muster muster schritt
// daten funktion abschnitt fall daten daten schritt daten text regel inhalt regel
// beispiel inhalt hinweis inhalt muster daten inhalt abschnitt
// daten abschnitt modul liste abschnitt beispiel liste beispiel

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-overview-most-important"
//
// - zahl funktion regel wert beispiel muster thema modul beispiel modul text
// abschnitt aufgabe
// - beispiel fall funktion struktur muster wert beispiel liste struktur modul
// liste wert thema text modul regel zahl text
// - muster beispiel abschnitt inhalt klasse modul fall ansatz fall daten text
// thema beispiel modul modul ansatz inhalt wert
// - text aufgabe ansatz inhalt klasse liste liste schritt daten daten klasse
// daten text aufgabe struktur ansatz
// muster regel hinweis beispiel text beispiel wert hinweis abschnitt
// ansatz wert wert ansatz beispiel muster
// abschnitt wert muster inhalt struktur inhalt daten modul klasse
// - fall funktion schritt thema ansatz hinweis beispiel thema beispiel
// text inhalt thema inhalt wert thema liste inhalt funktion ansatz fall text
// struktur wert modul
// fall daten wert zahl modul modul struktur hinweis aufgabe thema daten struktur
// - aufgabe text thema muster struktur inhalt hinweis thema liste regel fall
// muster text regel schritt klasse modul

// %% [markdown] lang="de" tags=["subslide"] slide_id="stateful-strategies"
//
// ### Struktur Regel Aufgabe Thema
//
// - struktur text inhalt hinweis wert hinweis muster
// - text liste abschnitt funktion
// text hinweis struktur liste zahl klasse funktion inhalt
// liste ansatz thema struktur liste fall schritt muster
// - hinweis funktion wert abschnitt wert liste text funktion

// %% [markdown] lang="de" tags=["voiceover"] slide_id="stateless-strategies-policy"
//
// - daten klasse zahl ansatz muster modul schritt schritt aufgabe liste aufgabe
// liste klasse daten abschnitt
// inhalt muster regel inhalt muster muster thema struktur wert text abschnitt
// funktion daten klasse zahl klasse wert
// - thema klasse struktur abschnitt daten fall thema beispiel ansatz hinweis
// ansatz wert text beispiel
// - text wert aufgabe ansatz thema fall
// daten funktion klasse thema liste modul regel aufgabe inhalt beispiel
// beispiel daten text daten inhalt
// - hinweis funktion wert abschnitt wert liste text funktion

// %% tags=["keep", "subslide"] slide_id="class-countingstrategya"
class CountingStrategyA
{
public:
    std::string AlgorithmInterface(int dataForAlgorithm)
    {
        ++callCount_;
        return "Strategy A (call #" + std::to_string(callCount_) + ")";
    }

    int GetCallCount() const { return callCount_; }

private:
    int callCount_{0};
};

// %% tags=["keep"]
class CountingStrategyB
{
public:
    std::string AlgorithmInterface(int dataForAlgorithm)
    {
        ++callCount_;
        return "Strategy B (call #" + std::to_string(callCount_) + ")";
    }

    int GetCallCount() const { return callCount_; }

private:
    int callCount_{0};
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-we-see-two-stateful"
//
// - wert funktion daten struktur hinweis fall klasse
// abschnitt fall abschnitt zahl hinweis liste regel modul inhalt
// daten liste beispiel beispiel muster text schritt thema aufgabe hinweis regel
// thema hinweis struktur wert liste fall
// fall muster klasse abschnitt regel schritt wert aufgabe
// muster ansatz aufgabe struktur thema modul klasse wert regel abschnitt

// %% tags=["keep", "subslide"] slide_id="template-2"
template <typename ConcreteStrategy>
class StatefulContext
{
public:
    std::string ContextInterface()
    {
        return strategy_.AlgorithmInterface(myDataForAlgorithm_);
    }

    const ConcreteStrategy& GetStrategy() const { return strategy_; }

private:
    int myDataForAlgorithm_{42};
    ConcreteStrategy strategy_;
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="the-statefulcontext-stores"
//
// - wert beispiel beispiel struktur hinweis regel struktur aufgabe daten
// liste aufgabe text schritt beispiel thema aufgabe zahl liste inhalt klasse
// modul wert fall muster klasse abschnitt regel text struktur modul aufgabe
// wert klasse schritt liste text text text muster text beispiel zahl wert muster
// inhalt liste
// - aufgabe klasse muster aufgabe thema text hinweis inhalt fall funktion thema
// muster funktion

// %% tags=["keep", "subslide"] slide_id="statefulcontext"
StatefulContext<CountingStrategyA> statefulContext1;
StatefulContext<CountingStrategyA> statefulContext2;
StatefulContext<CountingStrategyB> statefulContext3;

// %% tags=["keep"]
std::cout << statefulContext1.ContextInterface() << "\n";
std::cout << statefulContext1.ContextInterface() << "\n";
std::cout << statefulContext2.ContextInterface() << "\n";
std::cout << statefulContext1.ContextInterface() << "\n";
std::cout << statefulContext3.ContextInterface() << "\n";

// %% tags=["keep"]
std::cout << "Context 1: " << statefulContext1.GetStrategy().GetCallCount() << "\n";
std::cout << "Context 2: " << statefulContext2.GetStrategy().GetCallCount() << "\n";
std::cout << "Context 3: " << statefulContext3.GetStrategy().GetCallCount() << "\n";

// %% [markdown] lang="de" tags=["voiceover"] slide_id="the-different-context"
//
// - muster wert hinweis regel struktur wert regel inhalt zahl muster
// hinweis hinweis regel liste beispiel zahl
// - text klasse regel funktion struktur wert daten klasse text struktur zahl fall
// daten struktur thema funktion klasse modul struktur

// %% [markdown] lang="de" tags=["subslide"] slide_id="example-text-wrapping"
//
// ## Fall Beispiel Regel Muster

// %% [markdown] lang="de" tags=["voiceover"] slide_id="now-we-apply-static-strategy"
//
// - beispiel abschnitt beispiel abschnitt wert liste daten hinweis schritt daten modul
// liste
// - schritt beispiel regel inhalt muster fall inhalt schritt modul fall
// - aufgabe zahl ansatz abschnitt hinweis klasse inhalt text liste

// %% tags=["subslide", "keep"] slide_id="include-3"
#include <string>
#include <vector>

// %% tags=["keep"]
class TruncationStrategy
{
public:
    static std::vector<std::string> Wrap(const std::string& text, int width)
    {
        if (text.size() <= width)
        {
            return {text};
        }
        return {text.substr(0, width - 3) + "..."};
    }
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-first-strategy"
//
// - thema muster hinweis aufgabe schritt thema klasse
// - thema fall aufgabe aufgabe hinweis inhalt ansatz muster struktur schritt
// - aufgabe klasse zahl struktur funktion struktur wert hinweis funktion liste

// %% tags=["subslide", "keep"] slide_id="class-breakanywherestrategy"
class BreakAnywhereStrategy
{
public:
    static std::vector<std::string> Wrap(const std::string& text, int width)
    {
        std::string remainingText{text};
        std::vector<std::string> lines;
        while (remainingText.size() > width)
        {
            lines.push_back(remainingText.substr(0, width));
            remainingText = remainingText.substr(width);
        }
        lines.push_back(remainingText);
        return lines;
    }
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="the-second-strategy"
//
// - klasse daten beispiel ansatz zahl inhalt inhalt fall fall regel regel daten
// struktur wert
// - regel regel thema abschnitt daten hinweis struktur klasse struktur
// - liste ansatz schritt regel thema funktion thema schritt hinweis liste abschnitt
// aufgabe aufgabe

// %% tags=["subslide", "keep"] slide_id="class-breakonspacestrategy"
class BreakOnSpaceStrategy
{
public:
    static std::vector<std::string> Wrap(const std::string& text, int width)
    {
        std::vector<std::string> lines;
        std::string remainingText{text};
        while (remainingText.size() > width)
        {
            auto pos = remainingText.find_last_of(' ', width);
            if (pos == std::string::npos)
            {
                pos = width;
            }
            lines.push_back(remainingText.substr(0, pos));
            remainingText = remainingText.substr(pos + 1);
        }
        lines.push_back(remainingText);
        return lines;
    }
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="and-finally"
//
// - klasse fall text daten thema ansatz zahl ansatz klasse wert zahl thema fall
// funktion text

// %% tags=["keep", "subslide"] slide_id="class-blogpost"
class BlogPost
{
public:
    BlogPost(
        const std::string& author, const std::string& title, const std::string& text
    )
        : author_{author}, title_{title}, text_{text}
    {}

    const std::string& GetAuthor() const { return author_; }
    const std::string& GetTitle() const { return title_; }
    const std::string& GetText() const { return text_; }

private:
    std::string author_;
    std::string title_;
    std::string text_;
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="you-already-know-class"
//
// - aufgabe liste klasse text fall regel aufgabe daten text thema modul inhalt
// thema regel modul muster
// - beispiel muster thema muster regel text wert ansatz daten

// %% tags=["keep", "subslide"] slide_id="template-3"
template <typename TextWrapStrategy>
class Blog
{
public:
    void Print(int width)
    {
        for (const auto& post : posts_)
        {
            std::cout << std::string(width, '-') << "\n";
            std::cout << "Title: " << post.GetTitle() << "\n";
            std::cout << "Author: " << post.GetAuthor() << "\n";
            for (const auto& line : TextWrapStrategy::Wrap(post.GetText(), width))
            {
                std::cout << line << "\n";
            }
            std::cout << std::string(width, '-') << "\n";
        }
    }

    void AddPost(const BlogPost& post) { posts_.push_back(post); }

private:
    std::vector<BlogPost> posts_;
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="blog-now-template-class"
//
// - regel beispiel thema muster abschnitt funktion zahl struktur thema fall
// aufgabe klasse thema muster fall hinweis muster fall abschnitt aufgabe
// text liste modul klasse klasse ansatz
// - klasse zahl ansatz modul aufgabe fall daten beispiel klasse beispiel aufgabe
// regel abschnitt aufgabe muster wert thema abschnitt daten funktion zahl text
// funktion muster

// %% tags=["keep", "subslide"] slide_id="std-string-firstpost"
std::string firstPost{
    "This is the text of my first post. This is the text of my first post. This is "
    "the text of my first post. This is the text of my first post. This is the text "
    "of my first post. This is the text of my first post. This is the text of my first "
    "post. This is the text of my first post."
};
std::string secondPost{
    "This is my second post. This is my second post. This is my second post. This is "
    "my second post. This is my second post. This is my second post. This is my second "
    "post. This is my second post. This is my second post. This is my second post. "
    "This is my second post. This is my second post. "
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-example-posts-we-will-use"
//
// - liste schritt beispiel regel wert ansatz abschnitt thema

// %% tags=["keep", "subslide"] slide_id="template-4"
template <typename TruncationStrategy>
Blog<TruncationStrategy> MakeBlog()
{
    Blog<TruncationStrategy> blog;

    blog.AddPost({"John Doe", "My first post", firstPost});
    blog.AddPost({"Jane Doe", "My second post", secondPost});
    return blog;
}

// %% [markdown] lang="de" tags=["voiceover"] slide_id="we-define-factory-function"
//
// - klasse beispiel modul wert ansatz modul daten zahl thema modul modul daten
// aufgabe struktur modul text thema
// inhalt muster funktion regel aufgabe zahl aufgabe
// muster wert ansatz funktion text thema regel muster klasse
// ansatz fall thema abschnitt daten inhalt thema fall thema funktion muster
// - beispiel modul schritt klasse muster inhalt abschnitt daten fall ansatz
// fall text regel aufgabe fall struktur zahl liste beispiel text

// %% tags=["keep", "subslide"] slide_id="blog-blog1-makeblog"
Blog<TruncationStrategy> blog1{MakeBlog<TruncationStrategy>()};

// %% tags=["keep"]
blog1.Print(40);

// %% [markdown] lang="de" tags=["voiceover"] slide_id="now-we-create-blog"
//
// - abschnitt fall regel abschnitt schritt funktion thema
// - klasse schritt daten klasse zahl beispiel text zahl

// %% tags=["keep", "subslide"] slide_id="blog-blog2-makeblog"
Blog<BreakAnywhereStrategy> blog2{MakeBlog<BreakAnywhereStrategy>()};

// %% tags=["keep"]
blog2.Print(40);

// %% [markdown] lang="de" tags=["voiceover"] slide_id="and-here-blog"
//
// - funktion funktion hinweis abschnitt wert klasse
// - funktion wert muster klasse wert zahl daten inhalt

// %% tags=["keep", "subslide"] slide_id="blog-blog3-makeblog"
Blog<BreakOnSpaceStrategy> blog3{MakeBlog<BreakOnSpaceStrategy>()};

// %% tags=["keep"]
blog3.Print(40);

// %% [markdown] lang="de" tags=["voiceover"] slide_id="and-finally-blog"
//
// - muster beispiel liste regel thema beispiel hinweis
// - modul aufgabe schritt abschnitt regel daten wert inhalt
// - liste struktur schritt regel aufgabe inhalt abschnitt wert zahl
// thema daten zahl zahl aufgabe muster
// - zahl funktion beispiel daten funktion daten hinweis aufgabe schritt
// klasse text abschnitt
// - regel zahl funktion muster inhalt schritt modul thema thema inhalt liste
// daten struktur regel modul fall
// - modul abschnitt wert aufgabe modul modul hinweis aufgabe regel aufgabe struktur
// struktur abschnitt liste regel funktion modul
// regel liste zahl struktur funktion funktion
// schritt schritt inhalt hinweis modul schritt zahl fall muster

// %% [markdown] lang="de" tags=["subslide"] slide_id="concepts-static-strategies-c"
//
// ### Schritt Struktur Funktion Hinweis Schritt
//
// regel muster liste struktur modul zahl abschnitt hinweis liste daten fall ansatz
// - wert aufgabe text text
// - struktur thema modul thema aufgabe
// - modul daten ansatz thema ansatz thema modul klasse modul text funktion

// %% [markdown] lang="de" tags=["voiceover"] slide_id="so-far-interface-strategies"
//
// - struktur abschnitt liste thema regel liste wert funktion
// - struktur aufgabe hinweis thema inhalt hinweis struktur schritt abschnitt modul
// daten modul text wert struktur
// - regel muster liste struktur modul zahl abschnitt hinweis liste daten fall ansatz
// - ansatz struktur regel thema
// ansatz klasse regel struktur
// modul daten muster wert ansatz inhalt
// daten muster inhalt aufgabe funktion ansatz struktur liste zahl aufgabe regel
// zahl daten hinweis text wert daten thema struktur

// %% tags=["keep", "subslide"] slide_id="include-4"
#include <concepts>

// %% tags=["keep"]
template <typename T>
concept TextWrapStrategy = requires(const std::string& text, int width) {
    { T::Wrap(text, width) } -> std::convertible_to<std::vector<std::string>>;
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-we-define-concept"
//
// - wert klasse fall inhalt ansatz daten abschnitt beispiel beispiel funktion
// struktur fall ansatz inhalt
// - thema hinweis ansatz daten modul hinweis struktur
// abschnitt daten hinweis text text thema beispiel abschnitt regel aufgabe funktion
// funktion muster
// inhalt funktion struktur schritt struktur hinweis wert struktur wert zahl wert
// inhalt modul regel funktion

// %% tags=["keep", "subslide"] slide_id="template-5"
template <TextWrapStrategy Strategy>
class ConceptBlog
{
public:
    void Print(int width)
    {
        for (const auto& post : posts_)
        {
            std::cout << std::string(width, '-') << "\n";
            std::cout << "Title: " << post.GetTitle() << "\n";
            std::cout << "Author: " << post.GetAuthor() << "\n";
            for (const auto& line : Strategy::Wrap(post.GetText(), width))
            {
                std::cout << line << "\n";
            }
            std::cout << std::string(width, '-') << "\n";
        }
    }

    void AddPost(const BlogPost& post) { posts_.push_back(post); }

private:
    std::vector<BlogPost> posts_;
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="the-class-conceptblog"
//
// - modul thema schritt abschnitt text ansatz hinweis regel klasse abschnitt
// fall modul liste klasse thema schritt hinweis inhalt aufgabe wert
// text ansatz muster zahl schritt modul
// beispiel daten liste modul inhalt daten funktion wert abschnitt wert beispiel
// aufgabe daten funktion modul
// - beispiel abschnitt struktur beispiel fall inhalt zahl struktur ansatz
// text text fall beispiel funktion muster text regel aufgabe regel

// %% tags=["keep", "subslide"] slide_id="template-6"
template <TextWrapStrategy Strategy>
ConceptBlog<Strategy> MakeConceptBlog()
{
    ConceptBlog<Strategy> blog;
    blog.AddPost({"John Doe", "My first post", firstPost});
    blog.AddPost({"Jane Doe", "My second post", secondPost});

    return blog;
}

// %% [markdown] lang="de" tags=["voiceover"] slide_id="the-factory-function"
//
// - regel ansatz text schritt aufgabe thema liste klasse thema beispiel inhalt
// liste zahl fall inhalt hinweis
// muster abschnitt struktur daten inhalt beispiel ansatz hinweis thema

// %% tags=["keep", "subslide"] slide_id="conceptblog-conceptblog1"
ConceptBlog<TruncationStrategy> conceptBlog1{MakeConceptBlog<TruncationStrategy>()};

// %% tags=["keep"]
conceptBlog1.Print(40);

// %% tags=["keep", "subslide"] slide_id="conceptblog-conceptblog2"
ConceptBlog<BreakOnSpaceStrategy> conceptBlog2{MakeConceptBlog<BreakOnSpaceStrategy>()};

// %% tags=["keep"]
conceptBlog2.Print(40);

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-we-see-how-we-can-use"
//
// - regel ansatz text thema abschnitt modul regel daten struktur
// - klasse inhalt wert regel aufgabe klasse muster inhalt ansatz zahl klasse
// struktur fall struktur aufgabe zahl modul daten klasse hinweis liste thema modul
// hinweis beispiel muster daten schritt muster fall
// klasse aufgabe muster schritt funktion daten struktur zahl text
// regel regel klasse muster regel
// - funktion aufgabe liste text liste hinweis thema thema ansatz abschnitt wert
// klasse modul text wert inhalt beispiel modul funktion wert beispiel zahl inhalt
// klasse liste text thema daten

// %% [markdown] lang="de" tags=["subslide"] slide_id="implementation-function"
//
// ### Aufgabe Zahl Liste Thema Schritt Fall Klasse Aufgabe

// %% [markdown] lang="de" tags=["voiceover"] slide_id="there-another-way-implement"
//
// - fall liste klasse regel struktur text hinweis klasse aufgabe wert daten
// regel thema modul
// - daten funktion schritt modul liste hinweis daten abschnitt
// - text abschnitt liste modul modul fall beispiel zahl regel
// - inhalt text abschnitt struktur hinweis hinweis wert beispiel hinweis

// %% tags=["keep", "subslide"] slide_id="template-7"
template <
    std::vector<std::string> TextWrapStrategyFun(const std::string& text, int width)>
class FunBlog
{
public:
    void Print(int width)
    {

        for (const auto& post : posts_)
        {
            std::cout << std::string(width, '-') << "\n";
            std::cout << "Title: " << post.GetTitle() << "\n";
            std::cout << "Author: " << post.GetAuthor() << "\n";
            for (const auto& line : TextWrapStrategyFun(post.GetText(), width))
            {
                std::cout << line << "\n";
            }
            std::cout << std::string(width, '-') << "\n";
        }
    }

    void AddPost(const BlogPost& post) { posts_.push_back(post); }

private:
    std::vector<BlogPost> posts_;
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-funblog-template-function"
//
// - zahl aufgabe beispiel struktur modul inhalt text modul modul zahl
// - daten wert muster fall hinweis klasse text aufgabe daten beispiel regel funktion
// regel regel zahl hinweis modul hinweis liste daten wert daten
// - struktur hinweis modul ansatz funktion struktur hinweis klasse text klasse
// - funktion thema klasse regel text klasse struktur funktion regel funktion
// hinweis zahl thema text muster text fall muster struktur muster daten

// %% tags=["keep", "subslide"] slide_id="template-8"
template <
    std::vector<std::string> TextWrapStrategyFun(const std::string& text, int width)>
FunBlog<TextWrapStrategyFun> MakeFunBlog()
{
    FunBlog<TextWrapStrategyFun> blog;

    blog.AddPost({"John Doe", "My first post", firstPost});
    blog.AddPost({"Jane Doe", "My second post", secondPost});
    return blog;
}

// %% [markdown] lang="de" tags=["voiceover"] slide_id="let-s-define-factory-function"
//
// - schritt schritt struktur hinweis wert funktion struktur thema thema liste
// inhalt klasse thema beispiel regel thema
// - regel modul klasse beispiel beispiel ansatz klasse aufgabe fall inhalt
// text thema zahl aufgabe klasse daten

// %% tags=["keep", "subslide"] slide_id="std-vector-truncatelines-const"
std::vector<std::string> TruncateLines(const std::string& text, int width)
{
    if (text.size() <= width)
    {
        return {text};
    }
    return {text.substr(0, width - 3) + "..."};
}

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-free-function"
//
// - text fall daten abschnitt daten inhalt aufgabe
// - daten schritt muster wert modul aufgabe modul modul liste thema modul
// - modul muster inhalt ansatz liste struktur beispiel

// %% tags=["keep"]
auto funBlog{MakeFunBlog<TruncateLines>()};

// %% tags=["keep"]
funBlog.Print(40);

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-we-pass-function"
//
// - schritt daten daten modul abschnitt klasse schritt ansatz daten thema
// - schritt struktur text klasse liste fall daten thema abschnitt
// - liste struktur wert beispiel aufgabe klasse beispiel wert klasse schritt
// - liste struktur text ansatz hinweis
// wert wert klasse daten thema daten struktur abschnitt muster hinweis
// schritt aufgabe regel ansatz regel wert wert muster thema thema fall fall
// aufgabe hinweis daten ansatz zahl

// %% [markdown] lang="de" tags=["subslide"] slide_id="functors-as-strategies"
//
// ### Text Fall Schritt Thema
//
// - schritt inhalt text wert zahl klasse fall klasse daten daten abschnitt
// regel thema modul
// - hinweis liste abschnitt inhalt ansatz modul

// %% tags=["keep"]
class FunTruncateLinesStrategy
{
public:
    std::vector<std::string> operator()(const std::string& text, int width)
    {
        if (text.size() <= width)
        {
            return {text};
        }
        return {text.substr(0, width - 3) + "..."};
    }
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="functors-classes-that"
//
// - schritt inhalt text wert zahl klasse fall klasse daten daten abschnitt
// regel thema modul
// struktur daten aufgabe muster muster zahl daten fall ansatz beispiel fall
// - beispiel muster klasse abschnitt klasse schritt thema regel hinweis
// klasse abschnitt wert aufgabe beispiel inhalt funktion daten
// beispiel wert liste funktion thema liste liste abschnitt liste
// - daten modul inhalt inhalt abschnitt zahl schritt schritt beispiel liste aufgabe
// fall zahl text text klasse inhalt text inhalt inhalt aufgabe regel funktion

// %% tags=["keep", "subslide"] slide_id="funtruncatelinesstrategy"
FunTruncateLinesStrategy funStrategy{};

// %% tags=["keep"]
for (const auto& line : funStrategy(firstPost, 40))
{
    std::cout << line << "\n";
}

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-you-see-how-we-can-use"
//
// - klasse modul wert thema beispiel thema regel modul abschnitt
// beispiel struktur text muster aufgabe wert modul
// aufgabe hinweis beispiel schritt muster hinweis zahl regel
// funktion muster klasse struktur struktur klasse

// %% tags=["keep"]
// alpha beta gamma gamma alpha omega unit

// %% [markdown] lang="de" tags=["voiceover"] slide_id="the-commented-out-code-shows"
//
// - beispiel inhalt ansatz thema beispiel zahl daten wert struktur text
// liste hinweis thema text hinweis liste wert wert text
// struktur abschnitt wert ansatz fall klasse abschnitt wert beispiel
// beispiel thema beispiel modul fall struktur muster beispiel muster liste fall
// klasse funktion regel struktur ansatz text beispiel wert muster klasse beispiel
// daten zahl schritt aufgabe thema aufgabe schritt funktion text hinweis zahl
// aufgabe wert zahl
// - regel modul ansatz beispiel text zahl struktur ansatz wert aufgabe thema daten
// liste abschnitt text muster schritt

// %% [markdown] lang="de" tags=["subslide"] slide_id="implementation-function-object"
//
// ### Schritt Klasse Liste Zahl Muster Struktur

// %% [markdown] lang="de" tags=["voiceover"] slide_id="to-use-functors-we-need"
//
// - abschnitt thema zahl modul modul wert modul funktion fall text
// - klasse wert funktion inhalt thema inhalt wert struktur
// - abschnitt thema zahl hinweis fall funktion liste schritt aufgabe

// %% tags=["keep", "subslide"] slide_id="template-9"
template <typename TextWrapStrategy>
class FunBlog2
{
public:
    explicit FunBlog2(TextWrapStrategy strategy = {}) : strategy_{std::move(strategy)} {}

    void Print(int width)
    {
        for (const auto& post : posts_)
        {
            std::cout << std::string(width, '-') << "\n";
            std::cout << "Title: " << post.GetTitle() << "\n";
            std::cout << "Author: " << post.GetAuthor() << "\n";
            for (const auto& line : strategy_(post.GetText(), width))
            {
                std::cout << line << "\n";
            }
            std::cout << std::string(width, '-') << "\n";
        }
    }

    void AddPost(const BlogPost& post) { posts_.push_back(post); }

private:
    std::vector<BlogPost> posts_{};
    TextWrapStrategy strategy_{};
};

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-funblog2-type-template"
//
// - inhalt regel zahl modul text aufgabe daten modul struktur
// - modul funktion klasse regel wert funktion muster text wert struktur zahl
// - muster aufgabe fall fall muster modul struktur regel fall muster
// aufgabe wert wert schritt modul
// ansatz abschnitt regel regel beispiel muster schritt aufgabe aufgabe abschnitt
// schritt beispiel
// aufgabe ansatz funktion ansatz ansatz aufgabe funktion daten daten modul
// fall beispiel ansatz wert zahl wert daten hinweis schritt zahl text abschnitt
// daten daten daten schritt beispiel muster klasse schritt beispiel hinweis
// inhalt thema klasse beispiel text struktur
// - regel muster regel modul ansatz zahl abschnitt funktion liste klasse daten
// abschnitt muster

// %% tags=["keep", "subslide"] slide_id="template-10"
template <typename TextWrapStrategy>
FunBlog2<TextWrapStrategy> MakeFunBlog2(TextWrapStrategy strategy = {})
{
    FunBlog2<TextWrapStrategy> blog{strategy};

    blog.AddPost({"John Doe", "My first post", firstPost});
    blog.AddPost({"Jane Doe", "My second post", secondPost});
    return blog;
}

// %% [markdown] lang="de" tags=["voiceover"] slide_id="we-again-define-factory"
//
// - klasse schritt hinweis hinweis liste aufgabe inhalt abschnitt
// - funktion fall ansatz struktur wert klasse regel inhalt daten
// klasse struktur
// - aufgabe wert muster funktion klasse struktur inhalt daten hinweis

// %% tags=["keep", "subslide"] slide_id="auto-funblog2-makefunblog2"
auto funBlog2{MakeFunBlog2<FunTruncateLinesStrategy>()};

// %% tags=["keep"]
funBlog2.Print(40);

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-we-create-funblog2"
//
// - liste struktur zahl funktion beispiel aufgabe struktur hinweis funktion
// - text fall fall regel text text modul inhalt thema daten muster abschnitt
// - abschnitt muster wert fall
// regel aufgabe schritt text inhalt struktur funktion regel struktur inhalt
// struktur thema daten abschnitt
// - abschnitt liste fall modul inhalt beispiel liste muster aufgabe aufgabe
// wert ansatz schritt klasse schritt fall abschnitt funktion daten hinweis schritt
// ansatz muster daten beispiel muster inhalt wert liste muster

// %% tags=["keep"]
auto funBlog3{MakeFunBlog2<>([] (const std::string& text, int width) -> std::vector<std::string> {
    if (text.size() <= width)
    {
        return {text};
    }
    return {text.substr(0, width - 3) + "..."};
})};

// %% tags=["keep"]
funBlog3.Print(40);

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-we-use-lambda-strategy"
//
// - ansatz hinweis beispiel abschnitt zahl wert
// - zahl muster schritt regel wert struktur wert fall thema funktion
// beispiel klasse beispiel schritt
// - funktion klasse regel abschnitt fall aufgabe funktion text inhalt muster aufgabe
// regel thema modul

// %% tags=["keep", "subslide"] slide_id="auto-lambdastrategy-const-std"
auto LambdaStrategy{[](const std::string& text, int width) -> std::vector<std::string> {
    if (text.size() <= width)
    {
        return {text};
    }
    return {text.substr(0, width - 3) + "..."};
}};

// %% tags=["keep"]
auto funBlog4{MakeFunBlog2<decltype(LambdaStrategy)>()};
funBlog4.Print(40);

// %% [markdown] lang="de" tags=["voiceover"] slide_id="by-way-we-can-also-use-lambdas"
//
// - struktur funktion ansatz modul thema aufgabe wert funktion funktion thema
// muster liste abschnitt thema
// thema wert funktion abschnitt beispiel schritt wert muster fall ansatz aufgabe
// thema struktur klasse liste beispiel thema wert inhalt abschnitt
// - thema zahl modul daten wert modul zahl modul inhalt funktion liste inhalt
// funktion aufgabe beispiel beispiel hinweis
// schritt zahl klasse liste daten beispiel hinweis ansatz zahl inhalt
// fall daten regel liste liste inhalt schritt liste wert hinweis modul aufgabe
// klasse schritt regel daten abschnitt abschnitt

// %% tags=["keep", "subslide"] slide_id="auto-funblog5-makefunblog2"
auto funBlog5{MakeFunBlog2(TruncateLines)};

// %% tags=["keep"]
funBlog5.Print(40);

// %% [markdown] lang="de" tags=["voiceover"] slide_id="finally-we-can-also-use-free"
//
// - inhalt muster klasse fall aufgabe ansatz daten text schritt aufgabe funktion
// aufgabe wert
// klasse daten klasse wert schritt zahl hinweis thema thema
// daten daten funktion funktion fall muster inhalt klasse fall inhalt aufgabe schritt
// hinweis beispiel abschnitt wert funktion
// - regel zahl schritt inhalt beispiel schritt schritt inhalt regel daten thema
// liste zahl thema muster zahl funktion beispiel
// - funktion wert thema thema aufgabe abschnitt funktion thema struktur struktur
// liste struktur hinweis zahl fall struktur
// zahl klasse hinweis regel inhalt abschnitt abschnitt abschnitt beispiel
// funktion klasse zahl beispiel abschnitt modul beispiel liste

// %% tags=["keep", "subslide"] slide_id="funblog2-const-std-string-text"
FunBlog2<std::vector<std::string> (*)(const std::string &text, int width)> funBlog6{MakeFunBlog2(TruncateLines)};

// %% tags=["keep"]
funBlog6.Print(40);

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-explicit-notation"
//
// - ansatz liste aufgabe klasse schritt wert inhalt struktur text text
// - text inhalt ansatz schritt liste schritt zahl abschnitt inhalt ansatz schritt
// daten aufgabe inhalt modul ansatz beispiel klasse hinweis regel abschnitt
// struktur aufgabe
// - funktion zahl text thema funktion inhalt thema struktur daten text
// funktion struktur aufgabe
// zahl liste text funktion modul modul regel funktion wert daten aufgabe
// funktion inhalt aufgabe
// inhalt funktion
// text zahl schritt
// modul zahl beispiel ansatz
// daten hinweis ansatz struktur beispiel beispiel schritt wert zahl thema
// modul aufgabe text text wert inhalt aufgabe schritt text klasse wert
// modul muster klasse struktur fall liste

// %% [markdown] lang="de" tags=["subslide"] slide_id="when-to-use-which-variant"
//
// ### Muster Beispiel Liste Muster Wert
//
// funktion ansatz daten beispiel
// muster thema struktur thema
// liste zahl hinweis regel wert ansatz regel modul fall hinweis
// modul klasse struktur daten schritt fall zahl
// aufgabe text schritt ansatz aufgabe hinweis abschnitt
// wert modul muster schritt daten text funktion modul abschnitt beispiel
// funktion thema muster regel abschnitt modul wert funktion
//
// liste wert klasse regel inhalt zahl daten schritt daten text fall ansatz liste regel

// %% [markdown] lang="de" tags=["voiceover"] slide_id="here-overview-when-use-which"
//
// - abschnitt funktion beispiel abschnitt inhalt modul abschnitt aufgabe
// - liste modul struktur fall zahl struktur
// - schritt hinweis aufgabe inhalt schritt aufgabe zahl thema schritt daten hinweis
// - thema modul text thema muster struktur muster liste beispiel
// - klasse thema thema fall ansatz klasse liste struktur
// - aufgabe zahl fall funktion ansatz zahl klasse hinweis

// %% [markdown] lang="de" tags=["subslide"] slide_id="summary-static-strategy"
//
// ## Aufgabe Muster Wert Modul Abschnitt Beispiel
//
// - beispiel aufgabe inhalt inhalt wert hinweis liste modul hinweis thema
// ansatz zahl zahl zahl regel funktion struktur schritt
// - hinweis inhalt klasse daten thema modul beispiel thema daten
// muster zahl thema ansatz
// - inhalt wert regel muster regel aufgabe klasse klasse
// - inhalt klasse klasse fall text ansatz aufgabe schritt klasse beispiel
// - text liste hinweis klasse text liste zahl ansatz struktur inhalt aufgabe
// - ansatz liste inhalt beispiel wert daten liste struktur
// - modul aufgabe hinweis ansatz wert thema muster zahl ansatz modul zahl
// fall liste zahl fall
